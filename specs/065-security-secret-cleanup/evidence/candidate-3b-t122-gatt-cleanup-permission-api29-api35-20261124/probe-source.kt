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
import java.io.File
import java.util.UUID
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidGattHostCleanupPermissionFailureT122DeviceTest {
    @Test
    fun cleanupPermissionFailureUsesFixedDiagnosticAndReleasesLegacyValue() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val exceptionMarker = "SEC065_T122_GATT_CLEANUP_PERMISSION_20261124"
        val hostMarker = "SEC065_T122_GATT_CLEANUP_HOST_20261124"
        val valueMarker = "SEC065_T122_GATT_CLEANUP_VALUE_20261124"
        val fixed = "AndroidFidoBleGattServerHost: Permission lost during GATT cleanup"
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
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.openGattServer(context, capture(callback)) } returns server
        every { server.addService(capture(service)) } answers {
            callback.captured.onServiceAdded(BluetoothGatt.GATT_SUCCESS, service.captured)
            true
        }
        every { server.clearServices() } throws SecurityException(exceptionMarker)
        every { device.address } returns hostMarker
        @Suppress("DEPRECATION")
        every { server.notifyCharacteristicChanged(device, characteristic, false) } returns true
        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())
        val started = host.start({}, { _, _ -> }, { _, _, _ -> }, {})
        assertTrue("synthetic GATT service registrations should succeed", started.isSuccess)

        if (android.os.Build.VERSION.SDK_INT < android.os.Build.VERSION_CODES.TIRAMISU) {
            @Suppress("DEPRECATION")
            val initiated = host.notifyCharacteristicChanged(device, characteristic, false, valueMarker.toByteArray())
            assertTrue("synthetic legacy notification should become pending", initiated)
            assertTrue("legacy characteristic should retain the pending value before cleanup", characteristic.value != null)
        }

        host.stop()

        if (android.os.Build.VERSION.SDK_INT < android.os.Build.VERSION_CODES.TIRAMISU) {
            assertNull("cleanup finally block should clear pending legacy characteristic value", characteristic.value)
        }
        val output = if (logFile.isFile) logFile.readText().drop(oldLength.toInt()) else ""
        assertTrue("fixed cleanup warning should reach the configured private writer", fixed in output)
        listOf(exceptionMarker, hostMarker, valueMarker).forEach { marker ->
            assertTrue("private output should omit marker $marker", marker !in output)
        }
    }
}
