package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.data.transport.BleNotificationWriter
import java.util.Base64
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Candidate-bound synthetic configured-writer probe; no Bluetooth hardware or host is used. */
@RunWith(AndroidJUnit4::class)
class BleNotificationWriterConfiguredOutputT122Test {
    @Test
    fun fixedDiagnosticsReachConfiguredDestinationsWithoutPacketOrFailureValues() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val runId = "SEC065_RUN_T122_BLE_WRITER_${System.currentTimeMillis()}"
        val marker = "SEC065_T122_BLE_PACKET_${System.currentTimeMillis()}"
        val packet = marker.encodeToByteArray()
        val encoded = Base64.getEncoder().encodeToString(packet)
        val hex = packet.joinToString("") { byte -> "%02X".format(byte) }
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val fileOffset = if (logFile.exists()) logFile.length() else 0L
        val scopes = mutableListOf<CoroutineScope>()

        fun newScope() = CoroutineScope(SupervisorJob() + Dispatchers.Default).also(scopes::add)

        fun writer(
            scope: CoroutineScope,
            maxMsgSize: Int = 1200,
            send: suspend (Long, ByteArray) -> Boolean,
            stalled: (Long) -> Unit = {},
        ) = BleNotificationWriter(
            scope = scope,
            maxMsgSize = maxMsgSize,
            sendGattNotification = send,
            onSessionStalled = stalled,
        )

        val expectedMessages =
            listOf(
                "BleNotificationWriter: Keepalive suppressed during response delivery",
                "BleNotificationWriter: Coalesced keepalive in queue",
                "BleNotificationWriter: Queue capacity exceeded",
                "BleNotificationWriter: GATT notification send failed — stalling session",
                "BleNotificationWriter: Notification timed out after 5000ms",
                "BleNotificationWriter: Failed to initiate GATT notification",
                "BleNotificationWriter: GATT notification initiation failed",
                "BleNotificationWriter: Delivery callback failed",
            )

        try {
            Log.i(CAPTURE_TAG, "$runId-BEGIN")

            val overflowWriter = writer(newScope(), maxMsgSize = 1, send = { _, _ -> true })
            val overflowPacket = ByteArray(1027)
            packet.copyInto(overflowPacket)
            assertFalse(overflowWriter.enqueue(overflowPacket, isKeepalive = false, sessionGeneration = 1L))
            overflowWriter.clear()
            overflowPacket.fill(0)

            val sendStarted = CountDownLatch(1)
            val allowSendToFinish = CompletableDeferred<Unit>()
            val coalesceScope = newScope()
            val coalesceWriter =
                writer(coalesceScope, send = { _, _ ->
                    sendStarted.countDown()
                    allowSendToFinish.await()
                    true
                })
            assertTrue(coalesceWriter.enqueue(byteArrayOf(1), isKeepalive = false, sessionGeneration = 2L))
            assertTrue(sendStarted.await(5, TimeUnit.SECONDS))
            assertTrue(coalesceWriter.enqueue(packet, isKeepalive = true, sessionGeneration = 2L))
            assertTrue(coalesceWriter.enqueue(packet, isKeepalive = true, sessionGeneration = 2L))
            coalesceWriter.markResponseTransmissionStarted(2L)
            assertFalse(coalesceWriter.enqueue(packet, isKeepalive = true, sessionGeneration = 2L))
            allowSendToFinish.complete(Unit)
            Thread.sleep(100)
            coalesceWriter.clear()

            val sendFailureStarted = CountDownLatch(1)
            val sendFailureWriter = writer(newScope(), send = { _, _ -> sendFailureStarted.countDown(); true })
            assertTrue(
                sendFailureWriter.enqueue(packet, isKeepalive = false, sessionGeneration = 3L) {
                    throw IllegalStateException("private callback=$marker")
                },
            )
            assertTrue(sendFailureStarted.await(5, TimeUnit.SECONDS))
            Thread.sleep(100)
            sendFailureWriter.onNotificationSent(false)
            sendFailureWriter.clear()

            val falseInitiationWriter = writer(newScope(), send = { _, _ -> false })
            assertTrue(falseInitiationWriter.enqueue(packet, isKeepalive = false, sessionGeneration = 4L))
            Thread.sleep(150)
            falseInitiationWriter.clear()

            val exceptionWriter = writer(newScope(), send = { _, _ -> throw SecurityException("private=$marker") })
            assertTrue(exceptionWriter.enqueue(packet, isKeepalive = false, sessionGeneration = 5L))
            Thread.sleep(150)
            exceptionWriter.clear()

            val timeoutStalled = CountDownLatch(1)
            val timeoutWriter =
                writer(
                    newScope(),
                    send = { _, _ -> true },
                    stalled = { timeoutStalled.countDown() },
                )
            assertTrue(timeoutWriter.enqueue(packet, isKeepalive = false, sessionGeneration = 6L))
            assertTrue("The fixed notification deadline should fire", timeoutStalled.await(8, TimeUnit.SECONDS))
            timeoutWriter.clear()

            Log.i(CAPTURE_TAG, "$runId-END")
            val processOutput = readProcessLogcat(instrumentation, Process.myPid())
            val beginIndex = processOutput.lastIndexOf("$runId-BEGIN")
            val endIndex = processOutput.indexOf("$runId-END", beginIndex + runId.length + 6)
            assertTrue("The process Logcat capture must include the start sentinel", beginIndex >= 0)
            assertTrue("The process Logcat capture must include the end sentinel", endIndex > beginIndex)
            val appLogcat = processOutput.substring(beginIndex, endIndex)
            expectedMessages.forEach { message -> assertTrue("Configured Logcat missing $message", appLogcat.contains(message)) }
            assertFalse("Logcat must omit the raw synthetic packet marker", appLogcat.contains(marker))
            assertFalse("Logcat must omit the Base64 synthetic packet marker", appLogcat.contains(encoded))
            assertFalse("Logcat must omit the hex synthetic packet marker", appLogcat.contains(hex))
            assertFalse("Logcat must omit exception and callback details", appLogcat.contains("private="))

            val privateOutput = logFile.readText().drop(fileOffset.toInt().coerceAtMost(logFile.readText().length))
            expectedMessages.filterNot { it.startsWith("BleNotificationWriter: Keepalive") || it.startsWith("BleNotificationWriter: Coalesced") }
                .forEach { message -> assertTrue("Configured private writer missing $message", privateOutput.contains(message)) }
            assertFalse("Private writer must omit raw/Base64/hex packet values", privateOutput.contains(marker) || privateOutput.contains(encoded) || privateOutput.contains(hex))
            assertFalse("Private writer must omit synthetic exception details", privateOutput.contains("private="))
        } finally {
            scopes.forEach(CoroutineScope::cancel)
            packet.fill(0)
        }
    }

    private fun readProcessLogcat(instrumentation: android.app.Instrumentation, pid: Int): String {
        val descriptor: ParcelFileDescriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 4000 --pid=$pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val CAPTURE_TAG = "SEC065-T122-BleWriter"
    }
}
