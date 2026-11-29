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
class T122TransportServiceDiagnosticReleaseSuccessProbeTest {
    @Test
    fun minifiedServiceSuccessfulStartAndStopUseOnlyFixedPrivateDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
            instrumentation.uiAutomation.grantRuntimePermission(context.packageName, Manifest.permission.BLUETOOTH_CONNECT)
            instrumentation.uiAutomation.grantRuntimePermission(context.packageName, Manifest.permission.POST_NOTIFICATIONS)
        }

        val authority = "${context.packageName}.t122transportprobe"
        val result =
            requireNotNull(
                context.contentResolver.call(
                    Uri.parse("content://$authority"),
                    "startStopSuccess",
                    null,
                    Bundle(),
                ),
            )
        assertFalse("diagnosticRelease target must be non-debuggable", result.getBoolean("targetDebuggable", true))
        assertTrue("Fido2TransportService did not stop after ACTION_STOP", result.getBoolean("serviceTerminated", false))
        assertTrue("Fido2TransportService foreground notification remained after ACTION_STOP", result.getBoolean("notificationRemoved", false))

        val appended = readAppended(context.filesDir.resolve("logs/fido2_crash_log.txt"), result.getLong("initialLogLength"))
        assertTrue("fixed service-active message was absent from the private writer", appended.contains(ACTIVE_MESSAGE))
        assertFalse("password text reached the private writer", appended.contains("password="))

        val targetPid = result.getInt("targetPid")
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=$targetPid -v brief")
        val targetLogcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        assertFalse("release Fido2 diagnostics must remain private", targetLogcat.contains(ACTIVE_MESSAGE))
        assertFalse("password text reached target process Logcat", targetLogcat.contains("password="))
        Log.i("T122ProbeEvidence", "private-writer-fixed-service-active-message: ${appended.contains(ACTIVE_MESSAGE)}")
        Log.i("T122ProbeEvidence", "target-logcat-fixed-service-active-count: ${targetLogcat.lineSequence().count { it.contains(ACTIVE_MESSAGE) }}")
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
        const val ACTIVE_MESSAGE = "FIDO2 transport is active — service running in foreground"
    }
}
