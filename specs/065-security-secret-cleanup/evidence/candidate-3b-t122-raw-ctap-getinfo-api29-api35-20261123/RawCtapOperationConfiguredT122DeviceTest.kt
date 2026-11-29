package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.domain.exception.Fido2Exception
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import com.chimali.core.security.api.MasterSeedProvider
import io.mockk.coEvery
import io.mockk.mockk
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class RawCtapOperationConfiguredT122DeviceTest {
    @Test
    fun getInfoProviderFailureUsesFixedConfiguredDiagnostic() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_RAW_GET_INFO_PROVIDER_DETAIL_20261123_D835"
        val provider = mockk<AuthenticatorInfoProvider>()
        coEvery { provider.getAuthenticatorInfo() } throws Fido2Exception.CryptographicException(marker)
        val operation = RawCtapOperationImpl(
            makeCredentialHandler = mockk<Ctap2MakeCredentialHandler>(relaxed = true),
            getAssertionHandler = mockk<Ctap2GetAssertionHandler>(relaxed = true),
            authenticatorInfoProvider = provider,
            responseBuilder = mockk<Ctap2ResponseBuilder>(relaxed = true),
            masterSeedProvider = mockk<MasterSeedProvider>(relaxed = true),
        )

        val result = operation.execute(byteArrayOf(RawCtapOperationImpl.CMD_GET_INFO))
        assertEquals(0x30.toByte(), result.status)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        assertTrue("configured private writer should contain the fixed GetInfo diagnostic", logFile.isFile)
        val output = logFile.readText()
        assertTrue("fixed GetInfo failure label should reach private writer", "RawCtapOperation: GetInfo failed; returning CTAP2_ERR_OTHER" in output)
        assertTrue("provider details must not reach private writer", marker !in output)
    }
}
