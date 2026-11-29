package com.chimali.fido2.data.crypto

import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.util.logging.AndroidLogDirectoryProvider
import com.chimali.fido2.util.logging.LocalCrashReportingLogWriter
import com.chimali.fido2.util.logging.PrivacyScrubbingLogWriter
import io.mockk.mockk
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class HmacSecretRotatedCrashLogConfiguredT122ProbeTest {
    @Test
    fun malformedHmacWarningsAreScrubbedInCurrentAndRotatedCrashFiles() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        Logger.setLogWriters(listOf(PrivacyScrubbingLogWriter(LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(context)))))
        Logger.setMinSeverity(Severity.Verbose)

        val current = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val rotated = context.filesDir.resolve("logs/fido2_crash_log.bak")
        val firstMarker = "SEC065_T122_HMAC_ROTATED_MARKER_2D31"
        val secondMarker = "SEC065_T122_HMAC_CURRENT_MARKER_8A56"
        val filler = "synthetic bounded diagnostic filler ".repeat(32768)
        val processor = HmacSecretProcessor(mockk(relaxed = true))

        assertNull(runBlockingProcess(processor, firstMarker))
        repeat(5) { Logger.i(filler) }
        assertNull(runBlockingProcess(processor, secondMarker))

        assertTrue("rotation should retain the prior HMAC warning in the backup", rotated.exists())
        val rotatedText = rotated.readText()
        val currentText = current.readText()
        assertTrue("backup should contain the privacy-scrubbed HMAC warning", rotatedText.contains("hmac-secret=[REDACTED]"))
        assertTrue("current file should contain the privacy-scrubbed HMAC warning", currentText.contains("hmac-secret=[REDACTED]"))
        assertFalse("backup must not contain the prior synthetic value", rotatedText.contains(firstMarker))
        assertFalse("current file must not contain the new synthetic value", currentText.contains(secondMarker))
        assertFalse("backup must not contain raw warning text", rotatedText.contains("saltEnc missing or wrong type"))
        assertFalse("current file must not contain raw warning text", currentText.contains("saltEnc missing or wrong type"))
    }

    private fun runBlockingProcess(processor: HmacSecretProcessor, marker: String): ByteArray? =
        kotlinx.coroutines.runBlocking {
            processor.process("SEC065_T122_HMAC_SYNTHETIC_CREDENTIAL", mapOf("saltEnc" to marker))
        }
}
