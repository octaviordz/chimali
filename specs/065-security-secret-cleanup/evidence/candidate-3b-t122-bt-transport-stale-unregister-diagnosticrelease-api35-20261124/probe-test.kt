package com.chimali.security

import android.Manifest
import android.net.Uri
import android.os.Build
import android.os.Bundle
import android.os.ParcelFileDescriptor
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Assert.assertFalse
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class T122BluetoothHidTransportDiagnosticReleaseProbeTest {
    @Test
    fun realTransportConnectPermissionFailureUsesFixedReleaseDiagnostic() {
        assumeTrue("BLUETOOTH_CONNECT runtime permission applies from API 31", Build.VERSION.SDK_INT >= Build.VERSION_CODES.S)
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val permission = Manifest.permission.BLUETOOTH_CONNECT
        val wasGranted = context.checkSelfPermission(permission) == android.content.pm.PackageManager.PERMISSION_GRANTED
        try {
            instrumentation.uiAutomation.revokeRuntimePermission(context.packageName, permission)
            assertFalse("Bluetooth connect permission must be denied for the target", context.checkSelfPermission(permission) == android.content.pm.PackageManager.PERMISSION_GRANTED)
            val result = requireNotNull(
                context.contentResolver.call(
                    Uri.parse("content://${context.packageName}.t122hidtransportprobe"),
                    METHOD_CONNECT_PERMISSION_FAILURE,
                    null,
                    Bundle(),
                ),
            )
            assertFalse("diagnosticRelease target must be non-debuggable", result.getBoolean(EXTRA_TARGET_DEBUGGABLE, true))
            val initialLength = result.getLong(EXTRA_INITIAL_LOG_LENGTH).toInt()
            val appended = context.filesDir.resolve("logs/fido2_crash_log.txt").readText().substring(initialLength)
            val outcome = result.getString(EXTRA_OUTCOME)
            val failureFrames = result.getString(EXTRA_SECURITY_EXCEPTION_FRAMES).orEmpty()
            System.out.println(
                "T122 Bluetooth release permission probe: outcome=$outcome, " +
                    "failureFrames=$failureFrames, " +
                    "wrapperDiagnostic=${result.getBoolean(EXTRA_WRAPPER_MESSAGE_PRESENT)}, " +
                    "transportDiagnostic=${result.getBoolean(EXTRA_TRANSPORT_MESSAGE_PRESENT)}",
            )
            assertEquals("Expected the API 35 stale-unregister permission denial to escape connect()", OUTCOME_ESCAPED_SECURITY_EXCEPTION, outcome)
            assertTrue("Escaped permission failure did not originate in BluetoothHidDevice.unregisterApp: $failureFrames", failureFrames.contains("BluetoothHidDevice.unregisterApp"))
            assertTrue("Private output observations disagree with provider result", result.getBoolean(EXTRA_WRAPPER_MESSAGE_PRESENT) == appended.contains(WRAPPER_PERMISSION_MESSAGE))
            assertTrue("Private output observations disagree with provider result", result.getBoolean(EXTRA_TRANSPORT_MESSAGE_PRESENT) == appended.contains(TRANSPORT_FAILURE_MESSAGE))
            assertFalse("getProfileProxy permission diagnostic unexpectedly matched stale-unregister denial", appended.contains(WRAPPER_PERMISSION_MESSAGE))
            assertFalse("Transport failure diagnostic unexpectedly matched uncaught stale-unregister denial", appended.contains(TRANSPORT_FAILURE_MESSAGE))
            assertFalse("Password text reached private output", appended.contains("password="))

            val pid = result.getInt(EXTRA_TARGET_PID)
            val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=$pid -v brief")
            val targetLogcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
            assertFalse("Wrapper permission diagnostic appeared in target process Logcat", targetLogcat.contains(WRAPPER_PERMISSION_MESSAGE))
            assertFalse("Transport failure diagnostic appeared in target process Logcat", targetLogcat.contains(TRANSPORT_FAILURE_MESSAGE))
            assertFalse("Password text reached target process Logcat", targetLogcat.contains("password="))
        } finally {
            if (wasGranted) instrumentation.uiAutomation.grantRuntimePermission(context.packageName, permission)
        }
    }

    private companion object {
        const val METHOD_CONNECT_PERMISSION_FAILURE = "connectPermissionFailure"
        const val EXTRA_TARGET_DEBUGGABLE = "targetDebuggable"
        const val EXTRA_TARGET_PID = "targetPid"
        const val EXTRA_INITIAL_LOG_LENGTH = "initialLogLength"
        const val EXTRA_OUTCOME = "outcome"
        const val EXTRA_SECURITY_EXCEPTION_FRAMES = "securityExceptionFrames"
        const val EXTRA_WRAPPER_MESSAGE_PRESENT = "wrapperMessagePresent"
        const val EXTRA_TRANSPORT_MESSAGE_PRESENT = "transportMessagePresent"
        const val OUTCOME_RETURNED_FAILURE = "returned_failure"
        const val OUTCOME_ESCAPED_SECURITY_EXCEPTION = "escaped_security_exception"
        const val WRAPPER_PERMISSION_MESSAGE = "SecurityException in getProfileProxy - missing BLUETOOTH_CONNECT permission?"
        const val TRANSPORT_FAILURE_MESSAGE = "Bluetooth HID transport connection failed"
    }
}
