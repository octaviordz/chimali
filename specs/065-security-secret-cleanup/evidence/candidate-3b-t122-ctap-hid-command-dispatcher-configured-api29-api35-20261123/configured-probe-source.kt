package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.domain.exception.Fido2Exception
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CtapHidCommandDispatcherConfiguredT122DeviceTest {
    @Test
    fun getInfoProviderFailureUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_GET_INFO_PROVIDER_DETAIL_20261123"
        val fixed = "GetInfo failed; returning protocol error"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val cid = byteArrayOf(0x21, 0x43, 0x65, 0x07)
        val returnedPacket = byteArrayOf(0x09, 0x08, 0x07)
        val provider = mockk<AuthenticatorInfoProvider>()
        val responseBuilder = mockk<Ctap2ResponseBuilder>()
        coEvery { provider.getAuthenticatorInfo() } throws Fido2Exception.CryptographicException(marker)
        every { responseBuilder.errorResponse(cid, any()) } returns listOf(returnedPacket)
        val dispatcher =
            CtapHidCommandDispatcher(
                hidReportParser = HidReportParser(),
                responseBuilder = responseBuilder,
                getAssertionHandler = mockk<Ctap2GetAssertionHandler>(relaxed = true),
                authenticatorInfoProvider = provider,
                cborRequestOwner = mockk<CtapHidRequestOwner>(relaxed = true),
                u2fApduCommandHandler = mockk<U2fApduCommandHandler>(relaxed = true),
                isCurrentSession = { true },
                isChannelRegistered = { _, _ -> true },
                allocateCid = { null },
                sendPackets = { _, _ -> },
            )

        try {
            assertArrayEquals(returnedPacket, dispatcher.handleGetInfo(cid).single())
            val output = logFile.readText().drop(oldLength.toInt())
            assertTrue("fixed GetInfo diagnostic should reach the private writer", fixed in output)
            assertFalse("provider exception detail must not reach the private writer", marker in output)
        } finally {
            cid.fill(0)
            returnedPacket.fill(0)
        }
    }
}
