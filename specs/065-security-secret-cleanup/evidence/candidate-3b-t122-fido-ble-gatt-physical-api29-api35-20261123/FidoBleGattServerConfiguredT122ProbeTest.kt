package com.chimali.fido2.data.transport

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothGatt
import android.bluetooth.BluetoothGattCharacteristic
import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import io.mockk.every
import io.mockk.mockk
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class FidoBleGattServerConfiguredT122ProbeTest {
    @Test
    fun unauthenticatedCallbackUsesFixedConfiguredDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        val device = mockk<BluetoothDevice>()
        every { device.address } returns "SEC065_T122_BLE_ADDRESS_MARKER_351C"
        every { device.bondState } returns 777
        val controlPoint = mockk<BluetoothGattCharacteristic>()
        every { controlPoint.uuid } returns FidoBleGattServer.UUID_FIDO_CONTROL_POINT
        var responseStatus: Int? = null
        val sender = object : GattResponseSender {
            override fun sendResponse(device: BluetoothDevice, requestId: Int, status: Int, offset: Int, value: ByteArray?): Boolean {
                responseStatus = status
                return true
            }
            override fun notifyCharacteristicChanged(device: BluetoothDevice, characteristic: BluetoothGattCharacteristic, confirm: Boolean, value: ByteArray): Boolean = true
        }
        val sessionOwner = BleSessionOwner()
        assertTrue(sessionOwner.connectHost(device.address))
        val server = FidoBleGattServer(sessionOwner, sender, isDeviceAuthenticated = { false })
        val expected = "FidoBleGattServer: rejected unauthenticated GATT request"
        val marker = "SEC065_T122_BLE_ADDRESS_MARKER_351C"
        val pid = Process.myPid().toString()
        val before = readLogcat(instrumentation)
        try {
            server.onCharacteristicWriteRequest(device, 41, controlPoint, false, true, 0, byteArrayOf(0x81.toByte(), 0, 1, 0))
            assertEquals(BluetoothGatt.GATT_INSUFFICIENT_AUTHENTICATION, responseStatus)
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed unauthenticated-request diagnostic must reach Logcat", lines.any { it.contains(expected) })
            assertFalse("synthetic address and bond-state values must not reach Logcat", lines.any { it.contains(marker) || it.contains("777") })
            assertFalse("diagnostic must be newly emitted", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
