package com.chimali.fido2.data.transport

import com.chimali.fido2.testing.CapturedDiagnostics
import kotlin.test.Test
import kotlin.test.assertFalse
import kotlin.test.assertTrue
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.test.advanceTimeBy
import kotlinx.coroutines.test.runCurrent
import kotlinx.coroutines.test.runTest

@OptIn(ExperimentalCoroutinesApi::class)
class BleNotificationWriterDiagnosticPrivacyT122Test {
    @Test
    fun `all writer diagnostics omit synthetic packet and callback markers`() = runTest {
        val packetMarker = "SEC065_T122_BLE_PACKET_MARKER_20261126"
        val callbackMarker = "SEC065_T122_BLE_CALLBACK_MARKER_20261126"

        CapturedDiagnostics().use { diagnostics ->
            val overflowWriter = writer(this, maxMsgSize = 1)
            assertTrue(overflowWriter.enqueue(packetMarker.encodeToByteArray(), false, 1L))
            assertTrue(overflowWriter.enqueue(byteArrayOf(1), true, 1L))
            assertTrue(overflowWriter.enqueue(byteArrayOf(2), true, 1L))
            overflowWriter.markResponseTransmissionStarted(1L)
            assertFalse(overflowWriter.enqueue(packetMarker.encodeToByteArray(), true, 1L))
            assertFalse(overflowWriter.enqueue(ByteArray(1000), false, 1L))

            val acknowledgementWriter = writer(this)
            assertTrue(
                acknowledgementWriter.enqueue(byteArrayOf(3), false, 2L) {
                    error(callbackMarker)
                },
            )
            acknowledgementWriter.onNotificationSent(success = false)

            val rejectedWriter =
                writer(this, send = { _, _ -> false })
            assertTrue(rejectedWriter.enqueue(byteArrayOf(4), false, 3L))
            runCurrent()

            val exceptionWriter =
                writer(this, send = { _, _ -> throw SecurityException(packetMarker) })
            assertTrue(exceptionWriter.enqueue(byteArrayOf(5), false, 4L))
            runCurrent()

            val timeoutWriter = writer(this)
            assertTrue(timeoutWriter.enqueue(byteArrayOf(6), false, 5L))
            runCurrent()
            advanceTimeBy(BleNotificationWriter.NOTIFICATION_TIMEOUT_MILLIS)
            runCurrent()

            assertTrue(diagnostics.containsMessage("Coalesced keepalive in queue"))
            assertTrue(diagnostics.containsMessage("Keepalive suppressed during response delivery"))
            assertTrue(diagnostics.containsMessage("Queue capacity exceeded"))
            assertTrue(diagnostics.containsMessage("GATT notification send failed"))
            assertTrue(diagnostics.containsMessage("Delivery callback failed"))
            assertTrue(diagnostics.containsMessage("Failed to initiate GATT notification"))
            assertTrue(diagnostics.containsMessage("GATT notification initiation failed"))
            assertTrue(diagnostics.containsMessage("Notification timed out after 5000ms"))
            diagnostics.assertNoSensitiveValues(packetMarker, callbackMarker)
        }
    }

    private fun writer(
        scope: CoroutineScope,
        maxMsgSize: Int = 1200,
        send: suspend (Long, ByteArray) -> Boolean = { _, _ -> true },
    ) =
        BleNotificationWriter(
            scope = scope,
            maxMsgSize = maxMsgSize,
            sendGattNotification = send,
            onSessionStalled = {},
        )
}
