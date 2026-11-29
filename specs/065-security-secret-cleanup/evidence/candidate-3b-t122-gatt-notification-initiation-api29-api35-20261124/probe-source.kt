package com.chimali.fido2.data.transport

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothGatt
import android.bluetooth.BluetoothGattCharacteristic
import android.bluetooth.BluetoothGattServer
import android.bluetooth.BluetoothGattServerCallback
import android.bluetooth.BluetoothGattService
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothStatusCodes
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import io.mockk.slot
import java.io.File
import java.util.UUID
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidGattHostNotificationInitiationFailureT122DeviceTest {
    @Test
    fun rejectedNotificationInitiationUsesFixedDiagnosticAndReleasesValue() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val addressMarker = "SEC065_T122_GATT_INIT_HOST_20261124"
        val valueMarker = "SEC065_T122_GATT_INIT_VALUE_20261124"
        val fixedApi29 = "AndroidFidoBleGattServerHost: Legacy GATT notification initiation was rejected"
        val fixedApi33 = "AndroidFidoBleGattServerHost: GATT notification initiation failed"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>()
        val manager = mockk<BluetoothManager>()
        val server = mockk<BluetoothGattServer>(relaxed = true)
        val callback = slot<BluetoothGattServerCallback>()
        val service = slot<BluetoothGattService>()
        val device = mockk<BluetoothDevice>()
        val characteristic = BluetoothGattCharacteristic(
            UUID.fromString("f1d0fff1-deaa-ecee-b42f-c9ba7ed623bb"),
            BluetoothGattCharacteristic.PROPERTY_NOTIFY,
            BluetoothGattCharacteristic.PERMISSION_READ,
        )
        val payload = valueMarker.toByteArray()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.openGattServer(context, capture(callback)) } returns server
        every { server.addService(capture(service)) } answers {
            callback.captured.onServiceAdded(BluetoothGatt.GATT_SUCCESS, service.captured)
            true
        }
        every { device.address } returns addressMarker
        if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.TIRAMISU) {
            every { server.notifyCharacteristicChanged(device, characteristic, false, any()) } returns BluetoothStatusCodes.ERROR_UNKNOWN
        } else {
            @Suppress("DEPRECATION")
            every { server.notifyCharacteristicChanged(device, characteristic, false) } returns false
        }

        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())
        val start = host.start({}, { _, _ -> }, { _, _, _ -> }, {})
        assertTrue("synthetic GATT service registrations should succeed", start.isSuccess)
        val initiated = host.notifyCharacteristicChanged(device, characteristic, false, payload)
        assertFalse("a rejected GATT initiation should return false", initiated)
        if (android.os.Build.VERSION.SDK_INT < android.os.Build.VERSION_CODES.TIRAMISU) {
            assertNull("legacy failed initiation should clear characteristic value", characteristic.value)
        }
        val output = if (logFile.isFile) logFile.readText().drop(oldLength.toInt()) else ""
        val expected = if (android.os.Build.VERSION.SDK_INT >= android.os.Build.VERSION_CODES.TIRAMISU) fixedApi33 else fixedApi29
        assertTrue("fixed initiation failure diagnostic should reach the configured private writer", expected in output)
        assertFalse("synthetic host address must not reach the private writer", addressMarker in output)
        assertFalse("synthetic notification value must not reach the private writer", valueMarker in output)
        host.stop()
    }
}
