package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothHidDevice
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothProfile
import android.content.Context
import com.chimali.fido2.domain.exception.Fido2Exception
import com.chimali.fido2.testing.CapturedDiagnostics
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertTrue
import kotlinx.coroutines.test.runTest

class BluetoothHidDeviceWrapperPermissionFailureTest {
    @Test
    fun `profile proxy permission failure drops platform cause and message`() =
        runTest {
            val marker = "synthetic-profile-proxy-permission-detail"
            val adapter = mockk<BluetoothAdapter>()
            every { adapter.getProfileProxy(any(), any(), BluetoothProfile.HID_DEVICE) } throws
                SecurityException(marker)
            val manager = mockk<BluetoothManager>()
            every { manager.adapter } returns adapter
            val context = mockk<Context>(relaxed = true)
            every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
            val wrapper = BluetoothHidDeviceWrapper(context)
            setPrivateField(wrapper, "isReceiverRegistered", true)
            val diagnostics = CapturedDiagnostics()

            try {
                val result = wrapper.initialize()
                val failure = result.exceptionOrNull()

                assertTrue(failure is Fido2Exception.BluetoothPermissionDenied)
                assertEquals("Bluetooth permission denied", failure.message)
                assertEquals(null, failure.cause)
                diagnostics.assertNoSensitiveValues(marker)
                verify(exactly = 1) {
                    adapter.getProfileProxy(any(), any(), BluetoothProfile.HID_DEVICE)
                }
            } finally {
                wrapper.close()
                diagnostics.close()
            }
        }

    @Test
    fun `initialize retries when profile proxy request returns false`() =
        runTest {
            val adapter = mockk<BluetoothAdapter>()
            every { adapter.getProfileProxy(any(), any(), BluetoothProfile.HID_DEVICE) } returns false
            val manager = mockk<BluetoothManager>()
            every { manager.adapter } returns adapter
            val context = mockk<Context>(relaxed = true)
            every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
            val wrapper = BluetoothHidDeviceWrapper(context)
            setPrivateField(wrapper, "isReceiverRegistered", true)
            val diagnostics = CapturedDiagnostics()

            try {
                assertEquals(3, BluetoothHidConfigProvider.config.initMaxRetries)
                val result = wrapper.initialize()

                assertFalse(result.isSuccess)
                assertEquals("Failed to request HID proxy. Is Bluetooth on?", result.exceptionOrNull()?.message)
                verify(exactly = 3) {
                    adapter.getProfileProxy(any(), any(), BluetoothProfile.HID_DEVICE)
                }
                assertTrue(diagnostics.containsMessage("getProfileProxy returned false"))
            } finally {
                wrapper.close()
                diagnostics.close()
            }
        }

    @Test
    fun `stale unregister permission denial is diagnosed and returned without registering`() =
        runTest {
            val marker = "synthetic-stale-unregister-permission-detail"
            val adapter = mockk<BluetoothAdapter>(relaxed = true) { every { state } returns BluetoothAdapter.STATE_ON }
            val hid = mockk<BluetoothHidDevice>(relaxed = true)
            every { hid.unregisterApp() } throws SecurityException(marker)
            val wrapper = BluetoothHidDeviceWrapper(mockk<Context>(relaxed = true))
            setPrivateField(wrapper, "bluetoothAdapter\$delegate", lazyOf(adapter))
            setPrivateField(wrapper, "hidDevice", hid)
            val diagnostics = CapturedDiagnostics()

            try {
                val result = wrapper.registerApp()
                val failure = result.exceptionOrNull()

                assertTrue(failure is Fido2Exception.BluetoothPermissionDenied)
                assertEquals(
                    "Bluetooth permission denied while clearing stale HID registration",
                    failure.message,
                )
                assertEquals(null, failure.cause)
                assertTrue(diagnostics.containsMessage("unregisterApp() denied by Bluetooth permission"))
                diagnostics.assertNoSensitiveValues(marker)
                verify(exactly = 0) { hid.registerApp(any(), any(), any(), any(), any()) }
            } finally {
                wrapper.close()
                diagnostics.close()
            }
        }

    @Test
    fun `register permission denial is returned without platform cause or message`() =
        runTest {
            val marker = "synthetic-register-permission-detail"
            val adapter = mockk<BluetoothAdapter>(relaxed = true) { every { state } returns BluetoothAdapter.STATE_ON }
            val hid = mockk<BluetoothHidDevice>(relaxed = true)
            every { hid.registerApp(any(), any(), any(), any(), any()) } throws SecurityException(marker)
            val wrapper = BluetoothHidDeviceWrapper(mockk<Context>(relaxed = true))
            setPrivateField(wrapper, "bluetoothAdapter\$delegate", lazyOf(adapter))
            setPrivateField(wrapper, "hidDevice", hid)
            val diagnostics = CapturedDiagnostics()

            try {
                val result = wrapper.registerApp()
                val failure = result.exceptionOrNull()

                assertTrue(failure is Fido2Exception.BluetoothPermissionDenied)
                assertEquals("BLUETOOTH_ADVERTISE permission denied", failure.message)
                assertEquals(null, failure.cause)
                assertTrue(diagnostics.containsMessage("registerApp denied by Bluetooth permission"))
                diagnostics.assertNoSensitiveValues(marker)
            } finally {
                wrapper.close()
                diagnostics.close()
            }
        }

    private fun setPrivateField(
        instance: Any,
        name: String,
        value: Any?,
    ) {
        instance.javaClass
            .getDeclaredField(name)
            .apply { isAccessible = true }
            .set(instance, value)
    }
}
