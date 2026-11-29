package com.chimali.security

import android.Manifest
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.ParcelFileDescriptor
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.io.RandomAccessFile
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class T122TransportServiceDiagnosticReleaseProbeTest {
    @Test
    fun minifiedServiceConnectFailureUsesPrivateWriterAndOmitsLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_DIAG_RELEASE_SERVICE_CONNECT_FAILURE_20261124"
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            instrumentation.uiAutomation.grantRuntimePermission(context.packageName, Manifest.permission.BLUETOOTH_CONNECT)
            instrumentation.uiAutomation.grantRuntimePermission(context.packageName, Manifest.permission.POST_NOTIFICATIONS)
        }

        val authority = "${context.packageName}.t122transportprobe"
        val result =
            requireNotNull(
                context.contentResolver.call(
                    Uri.parse("content://$authority"),
                    "startConnectFailure",
                    null,
                    Bundle().apply { putString("syntheticMarker", marker) },
                ),
            )
        assertFalse("diagnosticRelease target must be non-debuggable", result.getBoolean("targetDebuggable", true))

        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val appended = readAppended(logFile, result.getLong("initialLogLength"))
        assertTrue("fixed service connect diagnostic was absent from the R8 target's private writer", appended.contains(CONNECT_FAILURE_MESSAGE))
        assertFalse("synthetic marker reached the private writer", appended.contains(marker))
        assertFalse("synthetic exception text reached the private writer", appended.contains("password="))

        val targetPid = result.getInt("targetPid")
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=$targetPid -v brief")
        val targetLogcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        assertFalse("release Fido2 diagnostics must remain private", targetLogcat.contains(CONNECT_FAILURE_MESSAGE))
        assertFalse("synthetic marker reached target process Logcat", targetLogcat.contains(marker))
        assertFalse("synthetic exception text reached target process Logcat", targetLogcat.contains("password="))
        val privateLine = appended.lineSequence().filter { it.contains(CONNECT_FAILURE_MESSAGE) }.lastOrNull().orEmpty()
        Log.i("T122ProbeEvidence", "private-writer: $privateLine")
        Log.i("T122ProbeEvidence", "target-logcat-fixed-label-count: ${targetLogcat.lineSequence().count { it.contains(CONNECT_FAILURE_MESSAGE) }}")
    }

    private fun readAppended(file: File, initialLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < initialLength) 0L else initialLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }

    private companion object {
        const val CONNECT_FAILURE_MESSAGE = "Transport connect failed"
    }
}
