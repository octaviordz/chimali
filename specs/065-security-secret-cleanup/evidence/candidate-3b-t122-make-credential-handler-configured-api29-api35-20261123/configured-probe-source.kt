package com.chimali.fido2.ctap2

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.domain.exception.Fido2Exception
import com.chimali.fido2.domain.service.CeremonyLock
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Ctap2MakeCredentialHandlerConfiguredT122DeviceTest {
    @Test
    fun invalidCborDiagnosticUsesFixedConfiguredMessage() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_MAKE_CREDENTIAL_INVALID_CBOR_DETAIL_20261123"
        val fixed = "MakeCredential failed with a FIDO2 error"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val codec = mockk<CborCodec>(relaxed = true)
        val ceremonyLock = mockk<CeremonyLock>()
        every { ceremonyLock.tryLock() } returns true
        every { ceremonyLock.unlock() } returns Unit
        every { codec.decodeSensitiveRequest(any()) } throws Fido2Exception.InvalidFormatException(marker)
        val handler =
            Ctap2MakeCredentialHandler(
                cborCodec = codec,
                hidReportParser = mockk<HidReportParser>(relaxed = true),
                uiEventBus = mockk<Fido2UiEventBus>(relaxed = true),
                ceremonyLock = ceremonyLock,
            )
        val payload = byteArrayOf(0x01) + marker.encodeToByteArray()

        try {
            val result = handler.handleRaw(payload)
            assertEquals("invalid CBOR status should be preserved", 0x12.toByte(), result.status)
            val output = logFile.readText().drop(oldLength.toInt())
            assertTrue("fixed FIDO2 diagnostic should reach private writer", fixed in output)
            assertFalse("request and exception marker must not reach private writer", marker in output)
            verify(exactly = 1) { ceremonyLock.unlock() }
        } finally {
            payload.fill(0)
        }
    }
}
