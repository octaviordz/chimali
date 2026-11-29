package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.CtapHidMessage
import java.io.File
import java.util.concurrent.atomic.AtomicInteger
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.cancel
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CtapHidRequestOwnerRejectedAdmissionT122ProbeTest {
    @Test
    fun queueSaturationReportsBusyAndErasesRejectedOwner() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)
        val markers = (0 until CtapHidRequestOwner.MAX_ACTIVE_REQUESTS).map { "SEC065_T122_QUEUE_ACTIVE_${it}_20261124_51C9" }
        val activePayloads = markers.map(String::toByteArray)
        val activeChannels = (0 until CtapHidRequestOwner.MAX_ACTIVE_REQUESTS).map { byteArrayOf((it + 1).toByte(), 0x21, 0x32, 0x43) }
        val rejectedMarker = "SEC065_T122_QUEUE_REJECTED_SECRET_20261124_9C04"
        val rejectedPayload = rejectedMarker.toByteArray()
        val rejectedChannel = byteArrayOf(0x70, 0x21, 0x32, 0x43)
        val started = AtomicInteger()
        val busyCalls = AtomicInteger()
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val owner = CtapHidRequestOwner(
            scope = scope,
            dispatcher = { Dispatchers.Unconfined },
            monotonicNanos = { 29L },
            isSessionCurrent = { it == 88L },
            handleRequest = { _, _, _ ->
                started.incrementAndGet()
                awaitCancellation()
            },
            reportChannelBusy = { channelId, generation ->
                assertEquals("busy callback receives the rejected request generation", 88L, generation)
                assertTrue("busy callback receives the rejected channel", channelId.contentEquals(rejectedChannel))
                busyCalls.incrementAndGet()
            },
        )
        try {
            activeChannels.indices.forEach { index ->
                owner.dispatch(CtapHidMessage(activeChannels[index], 0x10, activePayloads[index]), 88L)
            }
            assertEquals("all allowed requests start", CtapHidRequestOwner.MAX_ACTIVE_REQUESTS, started.get())
            owner.dispatch(CtapHidMessage(rejectedChannel, 0x10, rejectedPayload), 88L)
            assertEquals("only the overflow request reports busy", 1, busyCalls.get())
            assertTrue("rejected payload is erased before dispatch returns", rejectedPayload.all { it == 0.toByte() })
            assertTrue("rejected channel is erased before dispatch returns", rejectedChannel.all { it == 0.toByte() })
            assertTrue("admitted requests remain owned until cancellation", activePayloads.all { bytes -> bytes.any { it != 0.toByte() } })
            val output = if (logFile.isFile) logFile.readText() else ""
            assertFalse("rejected synthetic marker must not reach private writer", rejectedMarker in output)
            assertFalse("active synthetic markers must not reach private writer", markers.any(output::contains))
        } finally {
            owner.cancelAll()
            scope.cancel()
        }
        assertTrue("cancelAll erases all admitted payloads", activePayloads.all { bytes -> bytes.all { it == 0.toByte() } })
        assertTrue("cancelAll erases all admitted channel identifiers", activeChannels.all { bytes -> bytes.all { it == 0.toByte() } })
    }

    @Test
    fun staleGenerationIsSilentlyRejectedAndErasedWithoutBusyResponse() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_STALE_GENERATION_SECRET_20261124_2A88"
        val payload = marker.toByteArray()
        val channelId = byteArrayOf(0x61, 0x22, 0x33, 0x44)
        val busyCalls = AtomicInteger()
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val owner = CtapHidRequestOwner(
            scope = scope,
            dispatcher = { Dispatchers.Unconfined },
            monotonicNanos = { 29L },
            isSessionCurrent = { it == 91L },
            handleRequest = { _, _, _ -> error("stale request must not reach handler") },
            reportChannelBusy = { _, _ -> busyCalls.incrementAndGet() },
        )
        try {
            owner.dispatch(CtapHidMessage(channelId, 0x10, payload), 90L)
            assertEquals("stale generation does not receive busy response", 0, busyCalls.get())
            assertTrue("stale payload is erased before dispatch returns", payload.all { it == 0.toByte() })
            assertTrue("stale channel is erased before dispatch returns", channelId.all { it == 0.toByte() })
            val output = if (logFile.isFile) logFile.readText() else ""
            assertFalse("stale synthetic marker must not reach private writer", marker in output)
        } finally {
            owner.cancelAll()
            scope.cancel()
        }
    }
}
