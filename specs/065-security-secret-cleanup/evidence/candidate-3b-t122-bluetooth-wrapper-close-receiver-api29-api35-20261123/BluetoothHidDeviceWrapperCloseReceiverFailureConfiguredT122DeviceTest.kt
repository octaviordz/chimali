package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothHidDevice
import android.content.Context
import android.content.Intent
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
class BluetoothHidDeviceWrapperCloseReceiverFailureConfiguredT122DeviceTest {
    @Test
    fun receiverCleanupFailureUsesFixedConfiguredDiagnostic() {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val marker = "SEC065_T122_CLOSE_RECEIVER_PLATFORM_DETAIL_20261123"
        val fixed = "close: failed to unregister BT state receiver: system operation failed"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val wrapperContext = mockk<Context>(relaxed = true)
        every { wrapperContext.unregisterReceiver(any()) } throws IllegalArgumentException(marker)
        val wrapper = BluetoothHidDeviceWrapper(wrapperContext)
        setPrivateField(wrapper, "bluetoothAdapter\$delegate", lazyOf(mockk<BluetoothAdapter>(relaxed = true)))
        setPrivateField(wrapper, "hidDevice", mockk<BluetoothHidDevice>(relaxed = true))
        setPrivateField(wrapper, "isReceiverRegistered", true)

        wrapper.close()

        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed cleanup failure should reach private writer", fixed in output)
        assertFalse("platform exception detail must not reach private writer", marker in output)
        assertFalse("receiver cleanup should be marked complete after the failure", getPrivateField(wrapper, "isReceiverRegistered") as Boolean)
    }

    private fun setPrivateField(instance: Any, name: String, value: Any) {
        instance.javaClass.getDeclaredField(name).apply {
            isAccessible = true
            set(instance, value)
        }
    }

    private fun getPrivateField(instance: Any, name: String): Any? =
        instance.javaClass.getDeclaredField(name).apply { isAccessible = true }.get(instance)
}
