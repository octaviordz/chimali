package com.chimali.fido2.data.transport

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothGattCharacteristic
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.util.UUID
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BleGattTransportUnavailableConfiguredT122DeviceTest {
    @Test
    fun unavailableBluetoothFailureUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_BLE_UNAVAILABLE_THROWABLE_DETAIL_20261123"
        val fixed = "BleGattTransport: Bluetooth became unavailable during an active BLE session"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        var stopCount = 0
        val advertiser =
            object : BleAdvertiserController {
                override suspend fun startAdvertising(
                    serviceUuid: UUID,
                    onUnexpectedFailure: (Throwable) -> Unit,
                ): Result<Unit> = Result.success(Unit)

                override fun stopAdvertising() {
                    stopCount++
                }
            }
        val transport =
            BleGattTransport(
                rawCtapOperation =
                    object : RawCtapOperation {
                        override suspend fun execute(
                            request: ByteArray,
                            onKeepalive: ((Byte) -> Unit)?,
                        ) = RawCtapResult(byteArrayOf(0))
                    },
                advertiserController = advertiser,
                responseSender =
                    object : GattResponseSender {
                        override fun sendResponse(
                            device: BluetoothDevice,
                            requestId: Int,
                            status: Int,
                            offset: Int,
                            value: ByteArray?,
                        ) = true

                        override fun notifyCharacteristicChanged(
                            device: BluetoothDevice,
                            characteristic: BluetoothGattCharacteristic,
                            confirm: Boolean,
                            value: ByteArray,
                        ) = true
                    },
                coroutineScope = this,
            )

        transport.onBluetoothUnavailable(SecurityException(marker))

        assertEquals("Bluetooth is off; restore Bluetooth and retry", (transport.connectionState.value as Fido2ConnectionState.Error).message)
        assertEquals("unavailable state stops advertising", 1, stopCount)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed diagnostic should reach private writer", fixed in output)
        assertFalse("throwable detail must not reach private writer", marker in output)
    }
}
