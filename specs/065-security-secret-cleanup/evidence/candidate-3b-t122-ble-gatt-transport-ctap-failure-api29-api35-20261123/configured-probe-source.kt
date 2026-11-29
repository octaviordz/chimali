package com.chimali.fido2.data.transport

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothGattCharacteristic
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.util.UUID
import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BleGattTransportCtapFailureConfiguredT122DeviceTest {
    @Test
    fun ctapHandlerFailureUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_BLE_CTAP_THROWABLE_DETAIL_20261123"
        val fixed = "BleGattTransport: CTAP operation failed; returning CTAP2_ERR_OTHER"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val owner = BleSessionOwner()
        val advertiser =
            object : BleAdvertiserController {
                override suspend fun startAdvertising(
                    serviceUuid: UUID,
                    onUnexpectedFailure: (Throwable) -> Unit,
                ): Result<Unit> = Result.success(Unit)

                override fun stopAdvertising() = Unit
            }
        val transport =
            BleGattTransport(
                rawCtapOperation =
                    object : RawCtapOperation {
                        override suspend fun execute(
                            request: ByteArray,
                            onKeepalive: ((Byte) -> Unit)?,
                        ): RawCtapResult {
                            throw IllegalStateException(marker)
                        }
                    },
                sessionOwner = owner,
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
                deviceLookup = { null },
            )

        assertTrue(owner.connectHost("02:00:00:00:00:01"))
        assertTrue(owner.selectRevision(BleSessionOwner.REVISION_FIDO2_0x20))
        owner.setNotificationsEnabled(true)
        transport.onPacketReceived(byteArrayOf(BleGattTransport.CMD_MSG, 0, 1, 0x04))

        withTimeout(3_000) {
            while (!logFile.isFile || !logFile.readText().drop(oldLength.toInt()).contains(fixed)) {
                delay(20)
            }
        }
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed CTAP diagnostic should reach private writer", fixed in output)
        assertFalse("handler exception detail must not reach private writer", marker in output)
        transport.disconnect()
        Unit
    }
}
