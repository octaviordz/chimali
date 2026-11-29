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
import java.nio.file.Files
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class CrashLogWriteFailureT122ProbeTest {
    @Test
    fun failedSinkWriteUsesFixedFallbackWithoutSyntheticValues() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val marker = "SEC065_T122_WRITE_FAILURE_${System.currentTimeMillis()}"
        val runDirectory = context.filesDir.resolve("t122-write-failure-${System.currentTimeMillis()}")
        assertTrue("Unique temporary directory must be created", runDirectory.mkdir())
        try {
            val isolatedContext =
                object : ContextWrapper(context) {
                    override fun getFilesDir(): File = runDirectory
                }
            val writer = LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(isolatedContext))
            val activeLog = runDirectory.resolve("logs/fido2_crash_log.txt")
            assertTrue("Private log directory must exist", activeLog.parentFile?.isDirectory == true)
            assertTrue("Android /dev/full must exist", File("/dev/full").exists())
            Files.createSymbolicLink(activeLog.toPath(), File("/dev/full").toPath())

            val captured = ByteArrayOutputStream()
            val previousErr = System.err
            try {
                System.setErr(PrintStream(captured))
                writer.log(
                    Severity.Error,
                    "password=$marker",
                    "SEC065_TAG_$marker",
                    IllegalStateException("private=$marker"),
                )
            } finally {
                System.setErr(previousErr)
            }

            val fallback = captured.toString()
            val observedFallback =
                when {
                    fallback.contains("CrashReportingWriter: write failed") -> "write failed"
                    fallback.contains("CrashReportingWriter: local log unavailable") -> "local log unavailable"
                    fallback.contains("CrashReportingWriter: log rotation failed") -> "log rotation failed"
                    fallback.isBlank() -> "empty"
                    else -> "other fixed or unknown output"
                }
            assertTrue("Expected the write-failure fallback; observed $observedFallback", observedFallback == "write failed")
            assertFalse("Fallback must omit synthetic marker", fallback.contains(marker))
            assertFalse("Fallback must omit private path", fallback.contains(runDirectory.absolutePath))
            assertFalse("Fallback must omit exception details", fallback.contains("No space left"))
            assertTrue("The synthetic file must still be only a symlink", Files.isSymbolicLink(activeLog.toPath()))
        } finally {
            runDirectory.deleteRecursively()
        }
    }
}
