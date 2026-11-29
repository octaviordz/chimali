package com.chimali.fido2.data.transport

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothGatt
import android.bluetooth.BluetoothGattCharacteristic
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
import io.mockk.verify
import java.io.File
import java.util.UUID
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidGattHostLegacyNotificationPendingT122DeviceTest {
    @Test
    fun duplicatePendingNotificationKeepsFirstValueAndScrubsDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val firstAddress = "SEC065_T122_LEGACY_PENDING_HOST_ONE_20261124"
        val secondAddress = "SEC065_T122_LEGACY_PENDING_HOST_TWO_20261124"
        val firstMarker = "SEC065_T122_LEGACY_PENDING_VALUE_ONE_20261124"
        val secondMarker = "SEC065_T122_LEGACY_PENDING_VALUE_TWO_20261124"
        val fixed = "AndroidFidoBleGattServerHost: Legacy GATT notification already pending"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>()
        val manager = mockk<BluetoothManager>()
        val server = mockk<BluetoothGattServer>(relaxed = true)
        val callback = slot<BluetoothGattServerCallback>()
        val service = slot<BluetoothGattService>()
        val firstDevice = mockk<BluetoothDevice>()
        val secondDevice = mockk<BluetoothDevice>()
        val characteristic = BluetoothGattCharacteristic(
            UUID.fromString("f1d0fff1-deaa-ecee-b42f-c9ba7ed623bb"),
            BluetoothGattCharacteristic.PROPERTY_NOTIFY,
            BluetoothGattCharacteristic.PERMISSION_READ,
        )
        val firstValue = firstMarker.toByteArray()
        val secondValue = secondMarker.toByteArray()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.openGattServer(context, capture(callback)) } returns server
        every { server.addService(capture(service)) } answers {
            callback.captured.onServiceAdded(BluetoothGatt.GATT_SUCCESS, service.captured)
            true
        }
        every { firstDevice.address } returns firstAddress
        every { secondDevice.address } returns secondAddress
        @Suppress("DEPRECATION")
        every { server.notifyCharacteristicChanged(firstDevice, characteristic, false) } returns true

        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())
        var observedStatus: Int? = null
        val started = host.start({}, { _, status -> observedStatus = status }, { _, _, _ -> }, {})
        assertTrue("synthetic service registrations should succeed", started.isSuccess)

        @Suppress("DEPRECATION")
        val firstAccepted = host.notifyCharacteristicChanged(firstDevice, characteristic, false, firstValue)
        @Suppress("DEPRECATION")
        val secondAccepted = host.notifyCharacteristicChanged(secondDevice, characteristic, false, secondValue)

        assertTrue("first legacy notification should become pending", firstAccepted)
        assertFalse("second pending notification should be rejected", secondAccepted)
        assertArrayEquals("rejected second value must not replace the first pending value", firstValue, characteristic.value)
        verify(exactly = 1) { server.notifyCharacteristicChanged(firstDevice, characteristic, false) }
        verify(exactly = 0) { server.notifyCharacteristicChanged(secondDevice, characteristic, false) }

        callback.captured.onNotificationSent(firstDevice, BluetoothGatt.GATT_SUCCESS)
        assertEquals(BluetoothGatt.GATT_SUCCESS, observedStatus)
        assertNull("successful callback should clear the retained legacy characteristic value", characteristic.value)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed pending warning should reach the configured private writer", fixed in output)
        listOf(firstAddress, secondAddress, firstMarker, secondMarker).forEach { marker ->
            assertFalse("synthetic marker must not reach the private writer: $marker", marker in output)
        }
        host.stop()
    }
}
