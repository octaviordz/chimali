package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class LocalWriterActualFilesDirFallbackDiagnosticReleaseT122ProbeTest {
    @Test
    fun startupConfiguredWriterUsesFixedFallbackWhenIsolatedAppLogsPathIsUnavailable() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val targetContext = instrumentation.targetContext
        val appFilesDir = targetContext.filesDir
        val logsPath = File(appFilesDir, "logs")
        val backupPath = File(appFilesDir, "t122-logs-backup-${Process.myPid()}")
        val marker = "SEC065_T122_ACTUAL_FILES_DIR_MARKER_4C82"
        val originalErr = System.err
        val capturedErr = ByteArrayOutputStream()
        val capturedStream = PrintStream(capturedErr, true, Charsets.UTF_8.name())
        val hadExistingLogs = logsPath.exists()

        try {
            assertFalse("isolated backup path is unused", backupPath.exists())
            if (hadExistingLogs) {
                assertTrue("preserve existing diagnosticRelease logs", logsPath.renameTo(backupPath))
            }
            assertTrue("create a regular-file blocker at the actual app logs path", logsPath.createNewFile())
            logsPath.writeText(marker)

            System.setErr(capturedStream)
            Logger.i("CTAPHID_INIT: channel assigned; synthetic=$marker")

            val fallback = capturedErr.toString(Charsets.UTF_8.name())
            assertTrue(
                "startup-configured writer emits the fixed unavailable fallback",
                fallback.contains("CrashReportingWriter: local log unavailable"),
            )
            assertFalse("fallback omits synthetic message marker", fallback.contains(marker))
            assertFalse("fallback omits app files path", fallback.contains(appFilesDir.absolutePath))
            assertFalse("fallback omits filesystem exception detail", fallback.contains("not a directory"))

            val descriptor =
                instrumentation.uiAutomation.executeShellCommand(
                    "logcat -d --pid=${Process.myPid()} -v brief",
                )
            val logcat =
                ParcelFileDescriptor.AutoCloseInputStream(descriptor)
                    .bufferedReader()
                    .use { it.readText() }
            assertFalse("non-debuggable startup writer omits marker from Logcat", logcat.contains(marker))
            assertFalse("non-debuggable startup writer routes CTAPHID_INIT only to the private sink", logcat.contains("CTAPHID_INIT: channel assigned"))
            Log.i(
                "T122ProbeEvidence",
                "actual diagnosticRelease filesDir fallback assertions passed; synthetic markers absent from fallback and process Logcat",
            )
        } finally {
            System.setErr(originalErr)
            capturedStream.close()
            if (logsPath.isFile) {
                logsPath.delete()
            }
            if (backupPath.exists()) {
                assertTrue("restore preserved diagnosticRelease logs", backupPath.renameTo(logsPath))
            }
        }
    }
}
