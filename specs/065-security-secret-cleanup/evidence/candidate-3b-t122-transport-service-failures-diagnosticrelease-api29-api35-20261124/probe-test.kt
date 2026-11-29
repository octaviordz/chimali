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
class T122TransportFailureDiagnosticReleaseProbeTest {
    @Test
    fun retryCleanupAndReconnectFailuresStayPrivateAndFixed() {
        runProbe(
            method = T122TransportFailureReleaseProbeProvider.METHOD_RETRY_FAILURES,
            marker = "SEC065_T122_RELEASE_RETRY_FAILURES_20261124",
        )
    }

    @Test
    fun stopDisconnectFailureStaysPrivateAndFixed() {
        runProbe(
            method = T122TransportFailureReleaseProbeProvider.METHOD_STOP_DISCONNECT_FAILURE,
            marker = "SEC065_T122_RELEASE_STOP_FAILURE_20261124",
        )
    }

    private fun runProbe(method: String, marker: String) {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            instrumentation.uiAutomation.grantRuntimePermission(context.packageName, Manifest.permission.BLUETOOTH_CONNECT)
            instrumentation.uiAutomation.grantRuntimePermission(context.packageName, Manifest.permission.POST_NOTIFICATIONS)
        }

        val authority = "${context.packageName}.t122failureprobe"
        val result =
            requireNotNull(
                context.contentResolver.call(
                    Uri.parse("content://$authority"),
                    method,
                    null,
                    Bundle().apply { putString(T122TransportFailureReleaseProbeProvider.EXTRA_MARKER, marker) },
                ),
            )
        assertFalse("diagnosticRelease target must be non-debuggable", result.getBoolean(T122TransportFailureReleaseProbeProvider.EXTRA_TARGET_DEBUGGABLE, true))

        val appended = readAppended(context.filesDir.resolve("logs/fido2_crash_log.txt"), result.getLong(T122TransportFailureReleaseProbeProvider.EXTRA_INITIAL_LOG_LENGTH))
        val expectedMessages = requireNotNull(result.getStringArrayList(T122TransportFailureReleaseProbeProvider.EXTRA_EXPECTED_MESSAGES))
        expectedMessages.forEach { message ->
            assertTrue("fixed private diagnostic was absent: $message", appended.contains(message))
        }
        assertFalse("synthetic exception marker reached the private writer", appended.contains(marker))
        assertFalse("synthetic exception text reached the private writer", appended.contains("password="))

        val targetPid = result.getInt(T122TransportFailureReleaseProbeProvider.EXTRA_TARGET_PID)
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=$targetPid -v brief")
        val targetLogcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        expectedMessages.forEach { message ->
            assertFalse("release diagnostic reached target process Logcat: $message", targetLogcat.contains(message))
        }
        assertFalse("synthetic exception marker reached target process Logcat", targetLogcat.contains(marker))
        assertFalse("synthetic exception text reached target process Logcat", targetLogcat.contains("password="))
        Log.i("T122ProbeEvidence", "scenario=$method private-fixed-count=${expectedMessages.count(appended::contains)}")
        Log.i("T122ProbeEvidence", "scenario=$method target-logcat-fixed-count=${expectedMessages.sumOf { message -> targetLogcat.lineSequence().count { it.contains(message) } }}")
    }

    private fun readAppended(file: File, initialLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < initialLength) 0L else initialLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }
}
