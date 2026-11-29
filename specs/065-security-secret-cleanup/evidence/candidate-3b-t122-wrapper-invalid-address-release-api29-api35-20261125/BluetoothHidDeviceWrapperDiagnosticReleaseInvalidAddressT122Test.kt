package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperDiagnosticReleaseInvalidAddressT122Test {
    @Test
    fun invalidAddressErrorUsesPrivateDestinationAndNoLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_WRAPPER_INVALID_ADDRESS_${System.currentTimeMillis()}"
        assertFalse("diagnostic target is non-debuggable", context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
        val file = File(context.filesDir, "logs/fido2_crash_log.txt")
        val start = if (file.exists()) file.length() else 0L

        val wrapper = BluetoothHidDeviceWrapper(context)
        assertFalse("invalid synthetic address is rejected", wrapper.connect(marker))

        val appended = file.readFrom(start)
        assertTrue("fixed invalid-address diagnostic reaches private output", appended.contains("connect: invalid Bluetooth MAC address"))
        assertFalse("private output omits synthetic address", appended.contains(marker))

        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        assertFalse("release Logcat omits fixed diagnostic", logcat.contains("connect: invalid Bluetooth MAC address"))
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
