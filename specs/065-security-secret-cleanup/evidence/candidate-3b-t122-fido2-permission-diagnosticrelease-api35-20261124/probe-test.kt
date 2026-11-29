package com.chimali.security

import android.Manifest
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.ParcelFileDescriptor
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class T122TransportPermissionDiagnosticReleaseProbeTest {
    @Test
    fun deniedBluetoothPermissionUsesFixedPrivateDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assumeTrue("Bluetooth connect runtime permission applies from Android 12", Build.VERSION.SDK_INT >= Build.VERSION_CODES.S)
        val permission = Manifest.permission.BLUETOOTH_CONNECT
        val wasGranted = context.checkSelfPermission(permission) == android.content.pm.PackageManager.PERMISSION_GRANTED
        try {
            instrumentation.uiAutomation.revokeRuntimePermission(context.packageName, permission)
            assertFalse("The target must have Bluetooth connect permission revoked", context.checkSelfPermission(permission) == android.content.pm.PackageManager.PERMISSION_GRANTED)
            val marker = "SEC065_T122_RELEASE_PERMISSION_20261124"
            val result = requireNotNull(context.contentResolver.call(
                Uri.parse("content://${context.packageName}.t122permissionprobe"),
                T122TransportPermissionReleaseProbeProvider.METHOD_PERMISSION_REJECTED,
                null,
                Bundle().apply { putString(T122TransportPermissionReleaseProbeProvider.EXTRA_MARKER, marker) },
            ))
            assertFalse("diagnosticRelease target must be non-debuggable", result.getBoolean(T122TransportPermissionReleaseProbeProvider.EXTRA_TARGET_DEBUGGABLE, true))
            val message = requireNotNull(result.getString(T122TransportPermissionReleaseProbeProvider.EXTRA_EXPECTED_MESSAGE))
            val initialLength = result.getLong(T122TransportPermissionReleaseProbeProvider.EXTRA_INITIAL_LOG_LENGTH).toInt()
            val appended = context.filesDir.resolve("logs/fido2_crash_log.txt").readText().substring(initialLength)
            assertTrue("Fixed permission diagnostic was absent from private output", appended.contains(message))
            assertFalse("Synthetic marker reached private output", appended.contains(marker))
            assertFalse("Synthetic password text reached private output", appended.contains("password="))

            val targetPid = result.getInt(T122TransportPermissionReleaseProbeProvider.EXTRA_TARGET_PID)
            val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=$targetPid -v brief")
            val targetLogcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
            assertFalse("Permission diagnostic reached target process Logcat", targetLogcat.contains(message))
            assertFalse("Synthetic marker reached target process Logcat", targetLogcat.contains(marker))
            assertFalse("Synthetic password text reached target process Logcat", targetLogcat.contains("password="))
            Log.i("T122ProbeEvidence", "permission-rejected private-fixed-count=${appended.lineSequence().count { it.contains(message) }}")
            Log.i("T122ProbeEvidence", "permission-rejected target-logcat-fixed-count=${targetLogcat.lineSequence().count { it.contains(message) }}")
        } finally {
            if (wasGranted) instrumentation.uiAutomation.grantRuntimePermission(context.packageName, permission)
        }
    }
}
