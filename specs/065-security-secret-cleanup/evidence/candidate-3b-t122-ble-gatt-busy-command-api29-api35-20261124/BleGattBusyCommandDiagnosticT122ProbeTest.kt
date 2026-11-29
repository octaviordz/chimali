package com.chimali.security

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
import java.util.concurrent.atomic.AtomicInteger
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.cancel
import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class BleGattBusyCommandDiagnosticT122ProbeTest {
    @Test
    fun overlappingCommandUsesFixedConfiguredWarning() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val marker = "SEC065_T122_OVERLAPPING_CMD_MSG_${System.currentTimeMillis()}"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val sessionOwner = BleSessionOwner()
        val hostAddress = "02:00:00:00:65:24"
        assertTrue(sessionOwner.connectHost(hostAddress))
        assertTrue(sessionOwner.selectRevision(BleSessionOwner.REVISION_FIDO2_0x20))
        sessionOwner.setNotificationsEnabled(true)

        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val operationStarted = CompletableDeferred<Unit>()
        val operationCalls = AtomicInteger()
        val rawCtapOperation =
            object : RawCtapOperation {
                override suspend fun execute(
                    request: ByteArray,
                    onKeepalive: ((Byte) -> Unit)?,
                ): RawCtapResult {
                    operationCalls.incrementAndGet()
                    operationStarted.complete(Unit)
                    awaitCancellation()
                }
            }
        val transport =
            BleGattTransport(
                rawCtapOperation = rawCtapOperation,
                sessionOwner = sessionOwner,
                advertiserController =
                    object : BleAdvertiserController {
                        override suspend fun startAdvertising(
                            serviceUuid: UUID,
                            onUnexpectedFailure: (Throwable) -> Unit,
                        ): Result<Unit> = Result.success(Unit)

                        override fun stopAdvertising() = Unit
                    },
                responseSender =
                    object : GattResponseSender {
                        override fun sendResponse(
                            device: BluetoothDevice,
                            requestId: Int,
                            status: Int,
                            offset: Int,
                            value: ByteArray?,
                        ): Boolean = true

                        override fun notifyCharacteristicChanged(
                            device: BluetoothDevice,
                            characteristic: BluetoothGattCharacteristic,
                            confirm: Boolean,
                            value: ByteArray,
                        ): Boolean = true
                    },
                coroutineScope = scope,
                deviceLookup = { null },
            )

        val firstPayload = byteArrayOf(0x04)
        val firstFrames = frameMessage(BleGattTransport.CMD_MSG, firstPayload, sessionOwner.writeCapacity)
        val secondPayload = byteArrayOf(0x04) + marker.encodeToByteArray()
        val secondFrames = frameMessage(BleGattTransport.CMD_MSG, secondPayload, sessionOwner.writeCapacity)
        try {
            firstFrames.forEach(transport::onPacketReceived)
            operationStarted.await()
            secondFrames.forEach(transport::onPacketReceived)
            withTimeout(2_000) {
                while (!logFile.readAppendedText(startingLength).contains("BleGattTransport: Busy; rejecting overlapping CMD_MSG")) {
                    delay(10)
                }
            }
            val appended = logFile.readAppendedText(startingLength)
            assertTrue(appended.contains("BleGattTransport: Busy; rejecting overlapping CMD_MSG"))
            assertFalse(appended.contains(marker))
            assertFalse(appended.contains(marker.encodeToByteArray().joinToString("") { "%02x".format(it) }))
            assertEquals("Only the in-flight first CTAP message may invoke the handler", 1, operationCalls.get())
        } finally {
            firstPayload.fill(0)
            secondPayload.fill(0)
            firstFrames.forEach { it.fill(0) }
            secondFrames.forEach { it.fill(0) }
            scope.cancel()
        }
    }

    private fun File.readAppendedText(startingLength: Long): String {
        if (!exists()) return ""
        val text = readText()
        return if (length() >= startingLength) text.drop(startingLength.toInt()) else text
    }

    private fun frameMessage(
        command: Byte,
        payload: ByteArray,
        capacity: Int,
    ): List<ByteArray> {
        require(payload.size <= 0xffff)
        require(capacity >= 20)
        val frames = mutableListOf<ByteArray>()
        var offset = 0
        val firstLength = minOf(payload.size, capacity - 3)
        val first = ByteArray(3 + firstLength)
        first[0] = command
        first[1] = ((payload.size shr 8) and 0xff).toByte()
        first[2] = (payload.size and 0xff).toByte()
        payload.copyInto(first, destinationOffset = 3, startIndex = 0, endIndex = firstLength)
        frames += first
        offset += firstLength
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
