package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.CtapHidMessage
import java.io.File
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CtapHidRequestOwnerJobCancellationT122ProbeTest {
    @Test
    fun requestJobCancellationErasesRequestWithoutLoggingSyntheticValue() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_CTAPHID_JOB_CANCEL_SECRET_20261124_874A"
        val payload = marker.toByteArray()
        val channelId = byteArrayOf(0x42, 0x53, 0x64, 0x75)
        val enteredHandler = CompletableDeferred<Unit>()
        val waitForCancellation = CompletableDeferred<Unit>()
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val owner = CtapHidRequestOwner(
            scope = scope,
            dispatcher = { Dispatchers.Unconfined },
            monotonicNanos = { 29L },
            isSessionCurrent = { it == 42L },
            handleRequest = { _, _, _ ->
                enteredHandler.complete(Unit)
                waitForCancellation.await()
            },
            reportChannelBusy = { _, _ -> error("job cancellation must not become a busy response") },
        )
        try {
            owner.dispatch(CtapHidMessage(channelId, 0x10, payload), 42L)
            assertTrue("request handler started before cancellation", enteredHandler.isCompleted)
            owner.cancel(channelId, 42L)
            assertTrue("job cancellation synchronously erased request payload", payload.all { it == 0.toByte() })
            assertTrue("job cancellation synchronously erased channel identifier", channelId.all { it == 0.toByte() })
            val output = if (logFile.isFile) logFile.readText() else ""
            assertFalse("cancellation marker must not reach private writer", marker in output)
            assertFalse("job cancellation does not emit downstream-cancellation label", "Discarded request after its wallet owner was fenced" in output)
        } finally {
            owner.cancelAll()
            scope.cancel()
        }
    }
}