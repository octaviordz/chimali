package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothDevice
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
import io.mockk.slot
import io.mockk.verify
import java.io.File
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidAuthenticatorCallbackDiagnosticsT122DeviceTest {
    @Test
    fun successfulRegistrationAndConfirmationUseFixedConfiguredDiagnostics() {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_HID_SYNTHETIC_HOST_DETAIL_20261124"
        val registrationMessage = "App registered and advertising"
        val confirmationMessage = "Sending confirmation (skeleton)"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>(relaxed = true)
        val manager = mockk<BluetoothManager>()
        val adapter = mockk<BluetoothAdapter>()
        val hidDevice = mockk<BluetoothHidDevice>()
        val host = mockk<BluetoothDevice>()
        val callback = slot<BluetoothHidDevice.Callback>()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.adapter } returns adapter
        every { adapter.getProfileProxy(context, any(), BluetoothProfile.HID_DEVICE) } returns true
        every { host.name } returns marker
        every { hidDevice.registerApp(any(), any(), any(), any(), capture(callback)) } returns true

        val authenticator = BluetoothHidAuthenticatorImpl(context)
        authenticator.onServiceConnected(BluetoothProfile.HID_DEVICE, hidDevice)
        authenticator.startAdvertising()
        callback.captured.onAppStatusChanged(host, true)
        assertEquals(AuthenticatorState.ADVERTISING, authenticator.state.value)
        callback.captured.onConnectionStateChanged(host, BluetoothProfile.STATE_CONNECTED)
        assertEquals(AuthenticatorState.CONNECTED, authenticator.state.value)
        authenticator.sendConfirmation()

        verify(exactly = 1) { hidDevice.registerApp(any(), any(), any(), any(), any()) }
        val output = logFile.readText().drop(oldLength.toInt())
        assertFalse(
            "DEBUG callback diagnostics should not reach the INFO-and-higher private writer",
            registrationMessage in output || confirmationMessage in output,
        )
        assertFalse("synthetic host name must not reach private writer", marker in output)
    }
}
