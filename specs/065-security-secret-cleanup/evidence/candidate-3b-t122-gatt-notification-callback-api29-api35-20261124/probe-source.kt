package com.chimali.fido2.data.transport

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothGatt
import android.bluetooth.BluetoothGattServer
import android.bluetooth.BluetoothGattServerCallback
import android.bluetooth.BluetoothGattService
import android.bluetooth.BluetoothManager
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import io.mockk.slot
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidGattHostNotificationCallbackT122DeviceTest {
    @Test
    fun notificationFailureCallbackUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_GATT_NOTIFICATION_HOST_ADDRESS_20261124"
        val fixed = "AndroidFidoBleGattServerHost: GATT notification callback failed"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>()
        val manager = mockk<BluetoothManager>()
        val server = mockk<BluetoothGattServer>(relaxed = true)
        val callback = slot<BluetoothGattServerCallback>()
        val service = slot<BluetoothGattService>()
        val device = mockk<BluetoothDevice>()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.openGattServer(context, capture(callback)) } returns server
        every { server.addService(capture(service)) } answers {
            callback.captured.onServiceAdded(BluetoothGatt.GATT_SUCCESS, service.captured)
            true
        }
        every { device.address } returns marker

        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())
        var observedStatus: Int? = null
        val result = host.start(
            onPacketReceived = {},
            onNotificationSent = { _, status -> observedStatus = status },
            onConnectionStateChanged = { _, _, _ -> },
            onAuthenticationFailure = {},
        )
        assertTrue("synthetic GATT service registrations should succeed", result.isSuccess)

        callback.captured.onNotificationSent(device, BluetoothGatt.GATT_FAILURE)

        assertEquals(BluetoothGatt.GATT_FAILURE, observedStatus)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed callback warning should reach the private writer", fixed in output)
        assertFalse("synthetic host address must not reach the private writer", marker in output)
        host.stop()
    }
}
