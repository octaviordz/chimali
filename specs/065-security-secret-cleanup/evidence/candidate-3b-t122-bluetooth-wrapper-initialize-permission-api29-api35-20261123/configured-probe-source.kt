package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothProfile
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.domain.exception.Fido2Exception
import io.mockk.every
import io.mockk.mockk
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperInitializePermissionConfiguredT122DeviceTest {
    @Test
    fun profileProxyPermissionFailureUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val marker = "SEC065_T122_GET_PROFILE_PROXY_PERMISSION_DETAIL_20261123"
        val fixed = "SecurityException in getProfileProxy - missing BLUETOOTH_CONNECT permission?"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val wrapperContext = mockk<Context>(relaxed = true)
        val adapter = mockk<BluetoothAdapter>()
        every { adapter.getProfileProxy(any(), any(), BluetoothProfile.HID_DEVICE) } throws SecurityException(marker)
        val wrapper = BluetoothHidDeviceWrapper(wrapperContext)
        wrapper.javaClass.getDeclaredField("bluetoothAdapter\$delegate").apply {
            isAccessible = true
            set(wrapper, lazyOf(adapter))
        }

        var failure: Throwable? = null
        try {
            wrapper.initialize()
        } catch (caught: Throwable) {
            failure = caught
        }
        assertTrue("permission failure should map to the stable domain error", failure is Fido2Exception.BluetoothPermissionDenied)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed permission diagnostic should reach private writer", fixed in output)
        assertFalse("platform exception detail must not reach private writer", marker in output)
    }
}
