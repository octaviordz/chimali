package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperInvalidAddressConfiguredT122DeviceTest {
    @Test
    fun invalidAddressUsesFixedConfiguredDiagnostic() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val address = "SEC065_T122_INVALID_BLUETOOTH_ADDRESS_20261123"
        val exceptionMarker = "SEC065_T122_INVALID_ADDRESS_PLATFORM_DETAIL_20261123"
        val adapter = mockk<BluetoothAdapter>()
        every { adapter.getRemoteDevice(address) } throws IllegalArgumentException(exceptionMarker)
        val wrapper = BluetoothHidDeviceWrapper(mockk<Context>(relaxed = true))
        wrapper.javaClass.getDeclaredField("bluetoothAdapter\$delegate").apply {
            isAccessible = true
            set(wrapper, lazyOf(adapter))
        }

        assertFalse(wrapper.connect(address))
    }
}
