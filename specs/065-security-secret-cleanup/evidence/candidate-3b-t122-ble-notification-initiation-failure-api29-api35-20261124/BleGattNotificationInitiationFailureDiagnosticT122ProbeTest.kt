package com.chimali.security

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothGattCharacteristic
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.data.transport.BleAdvertiserController
import com.chimali.fido2.data.transport.BleGattTransport
import com.chimali.fido2.data.transport.BleSessionOwner
import com.chimali.fido2.data.transport.GattResponseSender
import com.chimali.fido2.data.transport.RawCtapOperation
import com.chimali.fido2.data.transport.RawCtapResult
import java.io.File
import java.util.UUID
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class BleGattNotificationInitiationFailureDiagnosticT122ProbeTest {
    @Test
    fun notificationInitiationFailureUsesFixedConfiguredWarnings() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val marker = "SEC065_T122_NOTIFICATION_INITIATION_FAILURE_${System.currentTimeMillis()}"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val owner = BleSessionOwner()
        val hostAddress = "02:00:00:00:65:26"
        assertTrue(owner.connectHost(hostAddress))
        assertTrue(owner.selectRevision(BleSessionOwner.REVISION_FIDO2_0x20))
        owner.setNotificationsEnabled(true)
        val adapter = BluetoothAdapter.getDefaultAdapter()
        assertTrue("Bluetooth adapter is required to create a synthetic device handle", adapter != null)
        val syntheticDevice = adapter!!.getRemoteDevice(hostAddress)
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val payload = byteArrayOf(0x04) + marker.encodeToByteArray()
        val frames = frameMessage(BleGattTransport.CMD_MSG, payload, owner.writeCapacity)
        val transport =
            BleGattTransport(
                rawCtapOperation = object : RawCtapOperation {
                    override suspend fun execute(request: ByteArray, onKeepalive: ((Byte) -> Unit)?): RawCtapResult =
                        RawCtapResult(byteArrayOf(0x00))
                },
                sessionOwner = owner,
                advertiserController = object : BleAdvertiserController {
                    override suspend fun startAdvertising(serviceUuid: UUID, onUnexpectedFailure: (Throwable) -> Unit) =
                        Result.success(Unit)
                    override fun stopAdvertising() = Unit
                },
                responseSender = object : GattResponseSender {
                    override fun sendResponse(device: BluetoothDevice, requestId: Int, status: Int, offset: Int, value: ByteArray?) = true
                    override fun notifyCharacteristicChanged(device: BluetoothDevice, characteristic: BluetoothGattCharacteristic, confirm: Boolean, value: ByteArray) = false
                },
                coroutineScope = scope,
                deviceLookup = { syntheticDevice },
            )
        try {
            frames.forEach(transport::onPacketReceived)
            withTimeout(8_000) {
                while (!logFile.readAppendedText(startingLength).contains("BleGattTransport: Notification stalled for 5 seconds; aborting session")) {
                    delay(20)
                }
            }
            delay(250)
            val appended = logFile.readAppendedText(startingLength)
            assertTrue(appended.contains("BleGattTransport: Notification stalled for 5 seconds; aborting session"))
            assertTrue(appended.contains("BleNotificationWriter: Failed to initiate GATT notification"))
            assertFalse(appended.contains(marker))
            assertFalse(appended.contains(marker.encodeToByteArray().joinToString("") { "%02x".format(it) }))
        } finally {
            payload.fill(0)
            frames.forEach { it.fill(0) }
            scope.cancel()
        }
    }

    private fun File.readAppendedText(startingLength: Long): String {
        if (!exists()) return ""
        val text = readText()
        return if (length() >= startingLength) text.drop(startingLength.toInt()) else text
    }

    private fun frameMessage(command: Byte, payload: ByteArray, capacity: Int): List<ByteArray> {
        val frames = mutableListOf<ByteArray>()
        var offset = 0
        val initialSize = minOf(payload.size, capacity - 3)
        val initial = ByteArray(3 + initialSize)
        initial[0] = command
        initial[1] = ((payload.size shr 8) and 0xff).toByte()
        initial[2] = (payload.size and 0xff).toByte()
        payload.copyInto(initial, destinationOffset = 3, endIndex = initialSize)
        frames += initial
        offset += initialSize
        var sequence = 0
        while (offset < payload.size) {
            val size = minOf(payload.size - offset, capacity - 1)
            val continuation = ByteArray(1 + size)
            continuation[0] = (sequence and 0x7f).toByte()
            payload.copyInto(continuation, destinationOffset = 1, startIndex = offset, endIndex = offset + size)
            frames += continuation
            offset += size
            sequence = (sequence + 1) and 0x7f
        }
        return frames
    }
}






