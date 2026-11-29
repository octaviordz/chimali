package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothHidDevice
import android.bluetooth.BluetoothProfile
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperCloseProxyPermissionConfiguredT122DeviceTest {
    @Test
    fun closeProxyPermissionFailureUsesFixedConfiguredDiagnostic() {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val marker = "SEC065_T122_CLOSE_PROFILE_PERMISSION_DETAIL_20261123"
        val fixed = "close: Bluetooth permission denied"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val wrapperContext = mockk<Context>(relaxed = true)
        val adapter = mockk<BluetoothAdapter>()
        val hid = mockk<BluetoothHidDevice>(relaxed = true)
        every { adapter.closeProfileProxy(BluetoothProfile.HID_DEVICE, hid) } throws SecurityException(marker)
        val wrapper = BluetoothHidDeviceWrapper(wrapperContext)
        setPrivateField(wrapper, "bluetoothAdapter\$delegate", lazyOf(adapter))
        setPrivateField(wrapper, "hidDevice", hid)

        wrapper.close()

        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed proxy-close failure should reach private writer", fixed in output)
        assertFalse("platform exception detail must not reach private writer", marker in output)
        assertNull("close should release the proxy reference despite the exception", getPrivateField(wrapper, "hidDevice"))
    }

    private fun setPrivateField(instance: Any, name: String, value: Any) {
        instance.javaClass.getDeclaredField(name).apply { isAccessible = true; set(instance, value) }
    }

    private fun getPrivateField(instance: Any, name: String): Any? =
        instance.javaClass.getDeclaredField(name).apply { isAccessible = true }.get(instance)
}
