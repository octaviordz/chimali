package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothHidDevice
import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import androidx.test.ext.junit.runners.AndroidJUnit4

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperInfoDestinationT122Test {
    @Test
    fun pairedConnectInfoReachesConfiguredPrivateFileAndLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_WRAPPER_INFO_${System.currentTimeMillis()}"
        assertTrue("test target is debuggable", context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
        Fido2Initializer.init(context)

        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val hidDevice = mockk<BluetoothHidDevice>()
        val pairedDevice = mockk<BluetoothDevice>()
        every { pairedDevice.bondState } returns BluetoothDevice.BOND_BONDED
        every { pairedDevice.address } returns marker
        every { pairedDevice.name } returns marker
        every { hidDevice.connect(pairedDevice) } returns true

        val wrapper = BluetoothHidDeviceWrapper(context)
        BluetoothHidDeviceWrapper::class.java.getDeclaredField("hidDevice").apply { isAccessible = true }.set(wrapper, hidDevice)
        assertTrue("mocked paired-device connection is initiated", wrapper.connect(pairedDevice))

        val appended = logFile.readFrom(if (logFile.exists() && logFile.length() < startingLength) 0L else startingLength)
        assertTrue("INFO diagnostic reaches configured private output", appended.contains("connect(paired device) initiated: true"))
        assertFalse("private output omits synthetic device identity", appended.contains(marker))

        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        assertTrue("INFO diagnostic reaches configured Logcat", logcat.contains("connect(paired device) initiated: true"))
        assertFalse("Logcat omits synthetic device identity", logcat.contains(marker))
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return inputStream().bufferedReader().use { reader ->
            if (offset > 0) reader.skip(offset)
            reader.readText()
        }
    }
}