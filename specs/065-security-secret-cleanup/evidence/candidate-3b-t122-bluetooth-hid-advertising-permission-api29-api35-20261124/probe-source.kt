package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothHidDevice
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothProfile
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.bluetooth.api.AuthenticatorState
import com.chimali.core.bluetooth.impl.BluetoothHidAuthenticatorImpl
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidAuthenticatorAdvertisingPermissionT122DeviceTest {
    @Test
    fun registerAppPermissionFailureUsesFixedConfiguredDiagnostic() {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_HID_ADVERTISING_PERMISSION_20261124"
        val fixed = "Bluetooth permission denied when starting advertisement"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>(relaxed = true)
        val manager = mockk<BluetoothManager>()
        val adapter = mockk<BluetoothAdapter>()
        val hidDevice = mockk<BluetoothHidDevice>()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.adapter } returns adapter
        every { adapter.getProfileProxy(context, any(), BluetoothProfile.HID_DEVICE) } returns true
        every { hidDevice.registerApp(any(), any(), any(), any(), any()) } throws SecurityException(marker)

        val authenticator = BluetoothHidAuthenticatorImpl(context)
        authenticator.onServiceConnected(BluetoothProfile.HID_DEVICE, hidDevice)
        authenticator.startAdvertising()

        verify(exactly = 1) { hidDevice.registerApp(any(), any(), any(), any(), any()) }
        assertTrue("failure leaves authenticator idle", authenticator.state.value == AuthenticatorState.IDLE)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed advertising failure diagnostic should reach private writer", fixed in output)
        assertFalse("synthetic exception detail must not reach private writer", marker in output)
    }
}
