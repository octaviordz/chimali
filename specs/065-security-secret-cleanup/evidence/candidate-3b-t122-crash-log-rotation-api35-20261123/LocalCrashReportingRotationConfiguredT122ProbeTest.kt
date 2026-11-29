package com.chimali.fido2.util.logging

import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.Fido2Initializer
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class LocalCrashReportingRotationConfiguredT122ProbeTest {
    @Test
    fun currentAndRotatedFilesContainOnlyScrubbedSyntheticDiagnostics() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val writer = PrivacyScrubbingLogWriter(LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(context)))
        Logger.setLogWriters(listOf(writer))
        Logger.setMinSeverity(Severity.Verbose)

        val current = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val rotated = context.filesDir.resolve("logs/fido2_crash_log.bak")
        val passwordMarker = "SEC065_T122_ROTATED_PASSWORD_MARKER_1A07"
        val pinMarker = "SEC065_T122_CURRENT_PIN_MARKER_7F2D"
        val filler = "synthetic bounded diagnostic filler ".repeat(32768)

        Logger.e("password: $passwordMarker", Throwable(passwordMarker))
        repeat(5) { Logger.i(filler) }
        Logger.e("pin: $pinMarker", Throwable(pinMarker))

        assertTrue("rotation should retain the prior log as the backup", rotated.exists())
        val rotatedText = rotated.readText()
        val currentText = current.readText()
        assertTrue("backup should retain the scrubbed prior diagnostic", rotatedText.contains("password=[REDACTED]"))
        assertTrue("backup should retain the throwable placeholder", rotatedText.contains("[throwable details omitted]"))
        assertTrue("current file should contain the scrubbed new diagnostic", currentText.contains("pin=[REDACTED]"))
        assertTrue("current file should retain the throwable placeholder", currentText.contains("[throwable details omitted]"))
        assertFalse("backup must not contain the synthetic password marker", rotatedText.contains(passwordMarker))
        assertFalse("current file must not contain the synthetic PIN marker", currentText.contains(pinMarker))
        assertFalse("rotated backup must not contain the new PIN marker", rotatedText.contains(pinMarker))
        assertFalse("current file must not contain the prior password marker", currentText.contains(passwordMarker))
    }
}
