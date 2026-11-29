package com.chimali.fido2.bluetooth

import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.mockk
import org.junit.Assert.assertFalse
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperAdapterMissingConfiguredT122DeviceTest {
    @Test
    fun stringConnectWithoutAdapterUsesFixedConfiguredDiagnostic() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val wrapper = BluetoothHidDeviceWrapper(mockk<Context>(relaxed = true))
        wrapper.javaClass.getDeclaredField("bluetoothAdapter\$delegate").apply {
            isAccessible = true
            set(wrapper, lazyOf(null))
        }

        assertFalse(wrapper.connect("SEC065_T122_CONNECT_NO_ADAPTER_ADDRESS_20261123"))
    }
}
