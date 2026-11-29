package com.chimali.security

import android.content.Context
import android.content.ContextWrapper
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Severity
import com.chimali.fido2.util.logging.AndroidLogDirectoryProvider
import com.chimali.fido2.util.logging.LocalCrashReportingLogWriter
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class CrashLogRotationFailureT122ProbeTest {
    @Test
    fun rotationFailureUsesFixedFallbackWithoutSyntheticValues() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val marker = "SEC065_T122_ROTATION_FAILURE_${System.currentTimeMillis()}"
        val runDirectory = context.filesDir.resolve("t122-rotation-failure-${System.currentTimeMillis()}")
        assertTrue("Unique temporary directory must be created", runDirectory.mkdir())
        try {
            val isolatedContext =
                object : ContextWrapper(context) {
                    override fun getFilesDir(): File = runDirectory
                }
            val writer =
                LocalCrashReportingLogWriter(
                    AndroidLogDirectoryProvider(isolatedContext),
                    maxFileSize = 32L,
                )
            val message = "password=$marker padding=${"x".repeat(100)}"
            writer.log(Severity.Error, message, "SEC065_TAG_$marker", IllegalStateException("private=$marker"))

            val logs = runDirectory.resolve("logs")
            val activeLog = logs.resolve("fido2_crash_log.txt")
            assertTrue("Initial synthetic record must be written", activeLog.isFile)
            assertTrue("Synthetic record must exceed the rotation threshold", activeLog.length() > 32L)

            val backupBlocker = logs.resolve("fido2_crash_log.bak")
            assertTrue("Backup blocker directory must be created", backupBlocker.mkdir())
            val blockerChild = backupBlocker.resolve("child.txt")
            blockerChild.writeText("block")
            assertTrue("Non-empty backup blocker must be created", blockerChild.isFile)

            val captured = ByteArrayOutputStream()
            val previousErr = System.err
            try {
                System.setErr(PrintStream(captured))
                writer.log(Severity.Error, message, "SEC065_TAG_$marker", IllegalStateException("private=$marker"))
            } finally {
                System.setErr(previousErr)
            }

            val fallback = captured.toString()
            assertTrue("Rotation failure must use its fixed fallback", fallback.contains("CrashReportingWriter: log rotation failed"))
            assertFalse("Fallback must omit synthetic marker", fallback.contains(marker))
            assertFalse("Fallback must omit private path", fallback.contains(runDirectory.absolutePath))
            assertFalse("Fallback must omit exception details", fallback.contains("not a directory"))

            val active = activeLog.readText()
            assertTrue("Current file must still contain a redacted record", active.contains("password=[REDACTED]"))
            assertFalse("Current file must omit raw marker", active.contains(marker))
            assertFalse("Current file must omit uppercase hex marker", active.contains(marker.encodeToByteArray().joinToString("") { "%02X".format(it) }))
        } finally {
            runDirectory.deleteRecursively()
        }
    }
}
