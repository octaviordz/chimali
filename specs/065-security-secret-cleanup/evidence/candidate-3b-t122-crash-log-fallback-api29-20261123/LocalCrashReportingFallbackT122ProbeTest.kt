package com.chimali.fido2.util.logging

import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Severity
import com.chimali.fido2.Fido2Initializer
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import okio.Path.Companion.toOkioPath

class LocalCrashReportingFallbackT122ProbeTest {
    @Test
    fun unavailableFileAndRotationTargetsEmitOnlyFixedFallbackMessages() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val originalErr = System.err
        val capturedErr = ByteArrayOutputStream()
        val syntheticStream = PrintStream(capturedErr, true, Charsets.UTF_8.name())
        val directoryMarker = "SEC065_T122_UNAVAILABLE_PATH_MARKER_18E4"
        val rotationMarker = "SEC065_T122_ROTATION_FAILURE_MARKER_63B1"
        val directoryBlocker = context.filesDir.resolve("t122-log-directory-blocker")
        val rotationDirectory = context.filesDir.resolve("t122-rotation-fallback")
        directoryBlocker.writeText("synthetic non-directory blocker")
        rotationDirectory.deleteRecursively()
        rotationDirectory.mkdirs()

        try {
            System.setErr(syntheticStream)

            val unavailableWriter =
                PrivacyScrubbingLogWriter(
                    LocalCrashReportingLogWriter(
                        object : LogDirectoryProvider {
                            override fun getLogDirectory() = directoryBlocker.toOkioPath()
                        },
                    ),
                )
            unavailableWriter.log(Severity.Error, "password: $directoryMarker", "synthetic", Throwable(directoryMarker))

            val current = rotationDirectory.resolve("fido2_crash_log.txt")
            current.writeText("synthetic current file beyond test limit")
            val backup = rotationDirectory.resolve("fido2_crash_log.bak")
            backup.mkdirs()
            backup.resolve("blocker.txt").writeText("synthetic rotation blocker")
            val rotationWriter =
                PrivacyScrubbingLogWriter(
                    LocalCrashReportingLogWriter(
                        object : LogDirectoryProvider {
                            override fun getLogDirectory() = rotationDirectory.toOkioPath()
                        },
                        maxFileSize = 16L,
                    ),
                )
            rotationWriter.log(Severity.Error, "pin: $rotationMarker", "synthetic", Throwable(rotationMarker))
        } finally {
            System.setErr(originalErr)
            syntheticStream.close()
        }

        val fallback = capturedErr.toString(Charsets.UTF_8.name())
        assertTrue("unavailable file path should use a fixed fallback", fallback.contains("CrashReportingWriter: local log unavailable") || fallback.contains("CrashReportingWriter: write failed"))
        assertTrue("failed rotation should use a fixed fallback", fallback.contains("CrashReportingWriter: log rotation failed"))
        assertFalse("fallback must not expose the directory-path marker", fallback.contains(directoryMarker))
        assertFalse("fallback must not expose the rotation marker", fallback.contains(rotationMarker))
        assertFalse("fallback must not expose throwable details", fallback.contains("password:") || fallback.contains("pin:"))
        assertFalse("fallback must not expose the synthetic filesystem path", fallback.contains(directoryBlocker.absolutePath) || fallback.contains(rotationDirectory.absolutePath))

        val currentText = currentFile(rotationDirectory).readText()
        assertTrue("rotation failure should retain only the scrubbed message in current file", currentText.contains("pin=[REDACTED]"))
        assertFalse("current file must not contain the marker", currentText.contains(rotationMarker))
    }

    private fun currentFile(directory: File): File = directory.resolve("fido2_crash_log.txt")
}
