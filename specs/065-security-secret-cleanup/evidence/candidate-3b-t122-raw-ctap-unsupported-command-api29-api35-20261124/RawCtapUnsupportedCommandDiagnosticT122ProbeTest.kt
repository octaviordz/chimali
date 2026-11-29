package com.chimali.security

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothGattCharacteristic
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.ChimaliApplication
import com.chimali.fido2.data.transport.BleAdvertiserController
import com.chimali.fido2.data.transport.BleGattTransport
import com.chimali.fido2.data.transport.BleSessionOwner
import com.chimali.fido2.data.transport.GattResponseSender
import com.chimali.fido2.data.transport.RawCtapOperation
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
import org.koin.android.ext.android.getKoin

class RawCtapUnsupportedCommandDiagnosticT122ProbeTest {
    @Test
    fun unsupportedCtapCommandUsesBoundedConfiguredDiagnostic() = runBlocking {
        val application = InstrumentationRegistry.getInstrumentation().targetContext.applicationContext as ChimaliApplication
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val marker = "SEC065_T122_UNKNOWN_CTAP_${System.currentTimeMillis()}"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val sessionOwner = BleSessionOwner()
        val hostAddress = "02:00:00:00:65:23"
        assertTrue(sessionOwner.connectHost(hostAddress))
        assertTrue(sessionOwner.selectRevision(BleSessionOwner.REVISION_FIDO2_0x20))
        sessionOwner.setNotificationsEnabled(true)

        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val rawOperation = application.getKoin().get<RawCtapOperation>()
        val transport =
            BleGattTransport(
                rawCtapOperation = rawOperation,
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

        val payload = byteArrayOf(0x7e) + marker.encodeToByteArray()
        val frames = frameMessage(BleGattTransport.CMD_MSG, payload, sessionOwner.writeCapacity)
        try {
            frames.forEach(transport::onPacketReceived)
            withTimeout(2_000) {
                while (logFile.readAppendedText(startingLength).contains("Unsupported CTAP2 command: 0x7e").not()) {
                    delay(10)
                }
            }
            val appended = logFile.readAppendedText(startingLength)
            assertTrue(appended.contains("Unsupported CTAP2 command: 0x7e"))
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
