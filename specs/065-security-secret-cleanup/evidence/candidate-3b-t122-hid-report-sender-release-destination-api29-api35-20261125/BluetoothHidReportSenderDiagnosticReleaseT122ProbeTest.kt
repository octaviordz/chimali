package com.chimali.security

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothHidDevice
import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class BluetoothHidReportSenderDiagnosticReleaseT122ProbeTest {
    @Test
    fun fixedWarningUsesPrivateFileAndDoesNotReachDiagnosticReleaseLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_HID_RELEASE_${System.currentTimeMillis()}"
        assertTrue("test target must be non-debuggable", context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE == 0)
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L

        val senderType = Class.forName("com.chimali.fido2.bluetooth.BluetoothHidReportSender")
        val sender = senderType.getDeclaredConstructor().newInstance()
        val send =
            senderType.getDeclaredMethod(
                "send",
                BluetoothHidDevice::class.java,
                BluetoothDevice::class.java,
                ByteArray::class.java,
            )
        send.isAccessible = true
        val input = marker.encodeToByteArray()
        val sent = send.invoke(sender, null, null, input) as Boolean
        input.fill(0)
        assertFalse("null-profile path returns false", sent)

        val appended = logFile.readFrom(if (logFile.length() < startingLength) 0 else startingLength)
        assertTrue("WARN diagnostic reaches the configured private writer", appended.contains("sendReport: HID device not available"))
        assertFalse("private file omits synthetic input", appended.contains(marker))

        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        assertFalse("non-debuggable target does not route this diagnostic to Logcat", logcat.contains("sendReport: HID device not available"))
        assertFalse("Logcat omits synthetic input", logcat.contains(marker))
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return inputStream().bufferedReader().use { reader ->
            if (offset > 0) reader.skip(offset)
            reader.readText()
        }
    }
}
