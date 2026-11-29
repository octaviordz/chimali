package com.chimali.security

import android.bluetooth.BluetoothManager
import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperDiagnosticReleaseProxyUnavailableT122Test {
    @Test
    fun noHidProxyWarningUsesPrivateDestinationAndNoLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "02:65:12:22:01:25"
        assertFalse("diagnostic target is non-debuggable", context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
        val adapter = (context.getSystemService(BluetoothManager::class.java))?.adapter
        assertNotNull("Bluetooth adapter object is available", adapter)
        val device = adapter!!.getRemoteDevice(marker)
        val file = File(context.filesDir, "logs/fido2_crash_log.txt")
        val start = if (file.exists()) file.length() else 0L

        val wrapper = BluetoothHidDeviceWrapper(context)
        assertFalse("no HID proxy rejects the request", wrapper.connect(device))

        val appended = file.readFrom(start)
        assertTrue("fixed proxy-unavailable WARN reaches private output", appended.contains("connect: HID device proxy not available"))
        assertFalse("private output omits synthetic address", appended.contains(marker))

        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        assertFalse("release Logcat omits fixed WARN", logcat.contains("connect: HID device proxy not available"))
        assertFalse("release Logcat omits synthetic address", logcat.contains(marker))
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return inputStream().bufferedReader().use { reader ->
            if (offset > 0L) reader.skip(offset)
            reader.readText()
        }
    }
}
