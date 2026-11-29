package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothHidDevice
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperUnregisterPermissionConfiguredT122DeviceTest {
    @Test
    fun unregisterPermissionFailureUsesFixedConfiguredDiagnostic() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_HID_UNREGISTER_PERMISSION_DETAIL_20261123"
        val fixed = "unregisterApp: Bluetooth permission denied"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val hid = mockk<BluetoothHidDevice>()
        every { hid.unregisterApp() } throws SecurityException(marker)
        val wrapper = BluetoothHidDeviceWrapper(mockk<Context>(relaxed = true))
        wrapper.javaClass.getDeclaredField("hidDevice").apply {
            isAccessible = true
            set(wrapper, hid)
        }

        wrapper.unregisterApp()

        val output = logFile.readText().drop(oldLength.toInt())
        assertFalse("unregister must absorb the platform permission failure", wrapper.connectionState.value is HidConnectionState.Connected)
        assertTrue("fixed permission diagnostic should reach the private writer", fixed in output)
        assertFalse("platform exception detail must not reach the private writer", marker in output)
    }
}
