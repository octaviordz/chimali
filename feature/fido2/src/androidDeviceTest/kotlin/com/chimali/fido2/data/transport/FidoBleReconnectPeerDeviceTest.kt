package com.chimali.fido2.data.transport

import android.Manifest
import android.bluetooth.BluetoothGatt
import android.bluetooth.BluetoothGattCharacteristic
import android.bluetooth.BluetoothGattServerCallback
import android.bluetooth.BluetoothGattService
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothProfile
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.filters.SdkSuppress
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicInteger
import java.util.concurrent.atomic.AtomicReference
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Test-only connectable FIDO UUID peer for the separate reconnect-stress device test. */
@RunWith(AndroidJUnit4::class)
@SdkSuppress(minSdkVersion = 31)
class FidoBleReconnectPeerDeviceTest {
    @Test(timeout = PEER_TEST_TIMEOUT_MILLIS)
    fun servesFidoGattForReconnectStressWhenExplicitlyEnabled() =
        runBlocking {
            val instrumentation = InstrumentationRegistry.getInstrumentation()
            assumeTrue(
                "Set runFidoBleReconnectPeer=true only on the selected physical GATT peer device.",
                InstrumentationRegistry.getArguments().getString("runFidoBleReconnectPeer") == "true",
            )

            val context = instrumentation.targetContext
            val permissionPackages = setOf(context.packageName, instrumentation.context.packageName)
            permissionPackages.forEach { packageName ->
                instrumentation.uiAutomation.grantRuntimePermission(
                    packageName,
                    Manifest.permission.BLUETOOTH_ADVERTISE,
                )
                instrumentation.uiAutomation.grantRuntimePermission(
                    packageName,
                    Manifest.permission.BLUETOOTH_CONNECT,
                )
            }
            permissionPackages.forEach { packageName ->
                val permissionContext = if (packageName == context.packageName) context else instrumentation.context
                assertTrue(
                    "$packageName must hold BLUETOOTH_ADVERTISE",
                    permissionContext.checkSelfPermission(Manifest.permission.BLUETOOTH_ADVERTISE) ==
                        android.content.pm.PackageManager.PERMISSION_GRANTED,
                )
                assertTrue(
                    "$packageName must hold BLUETOOTH_CONNECT",
                    permissionContext.checkSelfPermission(Manifest.permission.BLUETOOTH_CONNECT) ==
                        android.content.pm.PackageManager.PERMISSION_GRANTED,
                )
            }

            val bluetoothManager = requireNotNull(context.getSystemService(BluetoothManager::class.java))
            val adapter = requireNotNull(bluetoothManager.adapter) { "Bluetooth adapter is unavailable" }
            assertTrue("Bluetooth must be enabled on the selected peer", adapter.isEnabled)

            val connectedCount = AtomicInteger()
            val disconnectedCount = AtomicInteger()
            val failedStatusCount = AtomicInteger()
            val serviceAdded = CountDownLatch(1)
            val serviceStatus = AtomicReference<Int?>()
            val serverCallback =
                object : BluetoothGattServerCallback() {
                    override fun onServiceAdded(
                        status: Int,
                        service: BluetoothGattService,
                    ) {
                        if (service.uuid == FidoBleFraming.FIDO_SERVICE_UUID) {
                            serviceStatus.set(status)
                            serviceAdded.countDown()
                        }
                    }

                    override fun onConnectionStateChange(
                        device: android.bluetooth.BluetoothDevice,
                        status: Int,
                        newState: Int,
                    ) {
                        if (status != BluetoothGatt.GATT_SUCCESS) {
                            failedStatusCount.incrementAndGet()
                            return
                        }
                        when (newState) {
                            BluetoothProfile.STATE_CONNECTED -> connectedCount.incrementAndGet()
                            BluetoothProfile.STATE_DISCONNECTED -> disconnectedCount.incrementAndGet()
                        }
                    }
                }
            val server =
                requireNotNull(bluetoothManager.openGattServer(context, serverCallback)) {
                    "Android could not open a Bluetooth GATT server"
                }
            val scope = CoroutineScope(SupervisorJob() + Dispatchers.Default)
            val advertiser = NordicBleAdvertiserController(context, scope)
            try {
                val service = createFidoService()
                assertTrue("Android rejected the test FIDO GATT service", server.addService(service))
                assertTrue(
                    "FIDO GATT service was not registered within $SERVICE_READY_TIMEOUT_SECONDS seconds",
                    serviceAdded.await(SERVICE_READY_TIMEOUT_SECONDS, TimeUnit.SECONDS),
                )
                assertEquals(
                    "FIDO GATT service registration failed",
                    BluetoothGatt.GATT_SUCCESS,
                    serviceStatus.get(),
                )

                val advertising = advertiser.startAdvertising(FidoBleFraming.FIDO_SERVICE_UUID)
                assertTrue(
                    "FIDO reconnect peer could not advertise: ${advertising.exceptionOrNull()}",
                    advertising.isSuccess,
                )
                Logger.i {
                    "$LOG_MARKER READY serviceUuid=${FidoBleFraming.FIDO_SERVICE_UUID} " +
                        "holdMs=$PEER_ADVERTISING_HOLD_MILLIS"
                }
                delay(PEER_ADVERTISING_HOLD_MILLIS)
            } finally {
                advertiser.stopAdvertising()
                server.close()
                scope.cancel()
                Logger.i {
                    "$LOG_MARKER STOPPED successfulConnections=${connectedCount.get()} " +
                        "successfulDisconnectCallbacks=${disconnectedCount.get()} " +
                        "failedStatusCallbacks=${failedStatusCount.get()}"
                }
            }
        }

    private fun createFidoService() =
        BluetoothGattService(
            FidoBleFraming.FIDO_SERVICE_UUID,
            BluetoothGattService.SERVICE_TYPE_PRIMARY,
        ).apply {
            addCharacteristic(
                BluetoothGattCharacteristic(
                    FidoBleFraming.CONTROL_POINT_CHARACTERISTIC_UUID,
                    BluetoothGattCharacteristic.PROPERTY_WRITE or
                        BluetoothGattCharacteristic.PROPERTY_WRITE_NO_RESPONSE,
                    BluetoothGattCharacteristic.PERMISSION_WRITE,
                ),
            )
            addCharacteristic(
                BluetoothGattCharacteristic(
                    FidoBleFraming.STATUS_CHARACTERISTIC_UUID,
                    BluetoothGattCharacteristic.PROPERTY_NOTIFY,
                    BluetoothGattCharacteristic.PERMISSION_READ,
                ),
            )
            addCharacteristic(
                BluetoothGattCharacteristic(
                    FidoBleFraming.CONTROL_POINT_LENGTH_CHARACTERISTIC_UUID,
                    BluetoothGattCharacteristic.PROPERTY_READ,
                    BluetoothGattCharacteristic.PERMISSION_READ,
                ),
            )
            addCharacteristic(
                BluetoothGattCharacteristic(
                    FidoBleFraming.REVISION_BITFIELD_CHARACTERISTIC_UUID,
                    BluetoothGattCharacteristic.PROPERTY_READ or BluetoothGattCharacteristic.PROPERTY_WRITE,
                    BluetoothGattCharacteristic.PERMISSION_READ or BluetoothGattCharacteristic.PERMISSION_WRITE,
                ),
            )
        }

    private companion object {
        const val LOG_MARKER = "ChimaliBleReconnectPeer"
        const val SERVICE_READY_TIMEOUT_SECONDS = 10L
        const val PEER_ADVERTISING_HOLD_MILLIS = 4 * 60 * 1000L
        const val PEER_TEST_TIMEOUT_MILLIS = 5 * 60 * 1000L
    }
}
