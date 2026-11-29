package com.chimali.fido2.data.transport

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BleNotificationWriterT122ExtraDeviceTest {
    @Test
    fun queueBranchesAndDeliveryCallbackFailureUseFixedDiagnostics() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_BLE_NOTIFICATION_WRITER_PRIVATE_MARKER_20261124"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L

        val blocked = CompletableDeferred<Unit>()
        val release = CompletableDeferred<Unit>()
        val queuedWriter =
            BleNotificationWriter(
                scope = this,
                sendGattNotification = { _, _ ->
                    blocked.complete(Unit)
                    release.await()
                    true
                },
                onSessionStalled = {},
            )
        assertTrue(queuedWriter.enqueue("$marker-first".toByteArray(), false, 101L))
        withTimeout(2_000) { blocked.await() }
        assertTrue(queuedWriter.enqueue("$marker-keepalive-old".toByteArray(), true, 101L))
        assertTrue(queuedWriter.enqueue("$marker-keepalive-new".toByteArray(), true, 101L))
        queuedWriter.markResponseTransmissionStarted(101L)
        assertFalse(queuedWriter.enqueue("$marker-suppressed".toByteArray(), true, 101L))
        queuedWriter.clear()
        release.complete(Unit)

        val overflowBlocked = CompletableDeferred<Unit>()
        val overflowRelease = CompletableDeferred<Unit>()
        val stalled = CompletableDeferred<Long>()
        val overflowWriter =
            BleNotificationWriter(
                scope = this,
                maxMsgSize = 1,
                sendGattNotification = { _, _ ->
                    overflowBlocked.complete(Unit)
                    overflowRelease.await()
                    true
                },
                onSessionStalled = { stalled.complete(it) },
            )
        assertTrue(overflowWriter.enqueue(byteArrayOf(0x31), false, 202L))
        withTimeout(2_000) { overflowBlocked.await() }
        assertTrue(overflowWriter.enqueue(ByteArray(1025) { 0x32 }, false, 202L))
        assertFalse(overflowWriter.enqueue("$marker-overflow".toByteArray(), false, 202L))
        assertTrue(withTimeout(2_000) { stalled.await() } == 202L)
        overflowWriter.clear()
        overflowRelease.complete(Unit)

        val initiated = CompletableDeferred<Unit>()
        val callbackWriter =
            BleNotificationWriter(
                scope = this,
                sendGattNotification = { _, _ ->
                    initiated.complete(Unit)
                    true
                },
                onSessionStalled = {},
            )
        assertTrue(
            callbackWriter.enqueue(
                "$marker-callback".toByteArray(),
                false,
                303L,
                onDeliveryResult = { throw IllegalStateException(marker) },
            ),
        )
        withTimeout(2_000) { initiated.await() }
        callbackWriter.onNotificationSent(success = true)
        callbackWriter.clear()

        val timedOut = CompletableDeferred<Long>()
        val timeoutWriter =
            BleNotificationWriter(
                scope = this,
                sendGattNotification = { _, _ -> true },
                onSessionStalled = { timedOut.complete(it) },
            )
        assertTrue(timeoutWriter.enqueue("$marker-timeout".toByteArray(), false, 404L))
        assertTrue("writer timeout should stall its session", withTimeout(6_500) { timedOut.await() } == 404L)
        timeoutWriter.clear()

        val privateOutput = if (logFile.isFile) logFile.readText().drop(oldLength.toInt()) else ""
        val logcat = instrumentation.readProcessLogcat(Process.myPid())
        assertTrue("overflow warning should reach the private writer", "Queue capacity exceeded" in privateOutput)
        assertTrue("callback failure should reach the private writer", "Delivery callback failed" in privateOutput)
        assertTrue("timeout diagnostic should reach the private writer", "Notification timed out after 5000ms" in privateOutput)
        assertTrue("coalescing diagnostic should reach Logcat", "Coalesced keepalive in queue" in logcat)
        assertTrue("suppression diagnostic should reach Logcat", "Keepalive suppressed during response delivery" in logcat)
        assertTrue("overflow warning should reach Logcat", "Queue capacity exceeded" in logcat)
        assertTrue("callback failure should reach Logcat", "Delivery callback failed" in logcat)
        assertTrue("timeout diagnostic should reach Logcat", "Notification timed out after 5000ms" in logcat)
        assertFalse("synthetic payload or exception marker must not reach private output", marker in privateOutput)
        assertFalse("synthetic payload or exception marker must not reach Logcat", marker in logcat)

        val selectedLogcat =
            logcat.lineSequence()
                .filter {
                    "Keepalive suppressed during response delivery" in it ||
                        "Coalesced keepalive in queue" in it ||
                        "Queue capacity exceeded" in it ||
                        "Delivery callback failed" in it ||
                        "Notification timed out after 5000ms" in it
                }
                .joinToString("\n")
        privateOutput.lineSequence()
            .filter {
                "Queue capacity exceeded" in it ||
                    "Delivery callback failed" in it ||
                    "Notification timed out after 5000ms" in it
            }
            .forEach { Log.i(CAPTURE_TAG, "PRIVATE_FILE: $it") }
        selectedLogcat.lineSequence().filter { it.isNotBlank() }.forEach {
            Log.i(CAPTURE_TAG, "PROCESS_LOGCAT: $it")
        }
    }

    private fun android.app.Instrumentation.readProcessLogcat(pid: Int): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 500 --pid $pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val CAPTURE_TAG = "SEC065-T122-NW-CAPTURE"
    }
}
