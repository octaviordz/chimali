package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import io.mockk.mockk
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class RawCtapOperationConfiguredT122DeviceTest {
    @Test
    fun unsupportedCommandUsesFixedConfiguredDiagnostic() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_RAW_UNSUPPORTED_PAYLOAD_20261123_A5F2"
        val request = byteArrayOf(0xA5.toByte()) + marker.encodeToByteArray()
        val operation = RawCtapOperationImpl(
            makeCredentialHandler = mockk<Ctap2MakeCredentialHandler>(relaxed = true),
            getAssertionHandler = mockk<Ctap2GetAssertionHandler>(relaxed = true),
            authenticatorInfoProvider = mockk<AuthenticatorInfoProvider>(relaxed = true),
            responseBuilder = mockk<Ctap2ResponseBuilder>(relaxed = true),
            masterSeedProvider = mockk<MasterSeedProvider>(relaxed = true),
        )

        val result = operation.execute(request)
        assertEquals(RawCtapOperationImpl.CTAP2_ERR_UNSUPPORTED_CMD, result.status)
    }
}
