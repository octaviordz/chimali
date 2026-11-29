package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.CtapHidMessage
import java.io.File
import java.util.concurrent.atomic.AtomicInteger
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.cancel
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CtapHidRequestOwnerBulkCancellationT122ProbeTest {
    @Test
    fun generationCancellationErasesOnlyItsRequestWithoutLoggingSyntheticValue() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_CTAPHID_GENERATION_CANCEL_SECRET_20261124_C681"
        val payload = marker.toByteArray()
        val channelId = byteArrayOf(0x61, 0x72, 0x83.toByte(), 0x94.toByte())
        val handlerStarted = CompletableDeferred<Unit>()
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val owner = CtapHidRequestOwner(
            scope = scope,
            dispatcher = { Dispatchers.Unconfined },
            monotonicNanos = { 29L },
            isSessionCurrent = { it == 61L },
            handleRequest = { _, _, _ ->
                handlerStarted.complete(Unit)
                awaitCancellation()
            },
            reportChannelBusy = { _, _ -> error("generation cancellation must not become a busy response") },
        )
        try {
            owner.dispatch(CtapHidMessage(channelId, 0x10, payload), 61L)
            assertTrue("request handler started before generation cancellation", handlerStarted.isCompleted)
            owner.cancelGeneration(61L)
            assertTrue("generation cancellation erased its request payload", payload.all { it == 0.toByte() })
            assertTrue("generation cancellation erased its channel identifier", channelId.all { it == 0.toByte() })
            val output = if (logFile.isFile) logFile.readText() else ""
            assertFalse("generation cancellation marker must not reach private writer", marker in output)
            assertFalse("job cancellation must not emit downstream-cancellation label", "Discarded request after its wallet owner was fenced" in output)
        } finally {
            owner.cancelAll()
            scope.cancel()
        }
    }

    @Test
    fun cancelAllJoinsAndErasesEveryActiveRequestWithoutLoggingSyntheticValues() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)
        val firstMarker = "SEC065_T122_CTAPHID_CANCEL_ALL_FIRST_SECRET_20261124_9E71"
        val secondMarker = "SEC065_T122_CTAPHID_CANCEL_ALL_SECOND_SECRET_20261124_22AC"
        val firstPayload = firstMarker.toByteArray()
        val secondPayload = secondMarker.toByteArray()
        val firstChannel = byteArrayOf(0x71, 0x82.toByte(), 0x93.toByte(), 0xA4.toByte())
        val secondChannel = byteArrayOf(0x72, 0x83.toByte(), 0x94.toByte(), 0xA5.toByte())
        val firstStarted = CompletableDeferred<Unit>()
        val secondStarted = CompletableDeferred<Unit>()
        val count = AtomicInteger()
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val owner = CtapHidRequestOwner(
            scope = scope,
            dispatcher = { Dispatchers.Unconfined },
            monotonicNanos = { 29L },
            isSessionCurrent = { true },
            handleRequest = { _, _, _ ->
                if (count.incrementAndGet() == 1) firstStarted.complete(Unit) else secondStarted.complete(Unit)
                awaitCancellation()
            },
            reportChannelBusy = { _, _ -> error("cancelAll must not become a busy response") },
        )
        try {
            owner.dispatch(CtapHidMessage(firstChannel, 0x10, firstPayload), 71L)
            owner.dispatch(CtapHidMessage(secondChannel, 0x10, secondPayload), 72L)
            assertTrue("first request handler started", firstStarted.isCompleted)
            assertTrue("second request handler started", secondStarted.isCompleted)
            owner.cancelAll()
            assertTrue("cancelAll erased first request payload", firstPayload.all { it == 0.toByte() })
            assertTrue("cancelAll erased second request payload", secondPayload.all { it == 0.toByte() })
            assertTrue("cancelAll erased first channel identifier", firstChannel.all { it == 0.toByte() })
            assertTrue("cancelAll erased second channel identifier", secondChannel.all { it == 0.toByte() })
            val output = if (logFile.isFile) logFile.readText() else ""
            assertFalse("cancelAll markers must not reach private writer", firstMarker in output || secondMarker in output)
            assertFalse("job cancellation must not emit downstream-cancellation label", "Discarded request after its wallet owner was fenced" in output)
        } finally {
            owner.cancelAll()
            scope.cancel()
        }
    }
}
