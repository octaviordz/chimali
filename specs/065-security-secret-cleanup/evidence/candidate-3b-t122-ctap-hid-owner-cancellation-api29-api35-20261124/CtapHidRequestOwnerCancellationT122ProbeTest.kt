package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.CtapHidMessage
import java.io.File
import java.util.concurrent.CancellationException
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CtapHidRequestOwnerCancellationT122ProbeTest {
    @Test
    fun downstreamCancellationUsesFixedDiagnosticAndErasesRequest() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_CTAPHID_CANCEL_SECRET_20261124_6D31"
        val payload = marker.toByteArray()
        val channelId = byteArrayOf(0x31, 0x42, 0x53, 0x64)
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val owner = CtapHidRequestOwner(
            scope = scope,
            dispatcher = { Dispatchers.Unconfined },
            monotonicNanos = { 29L },
            isSessionCurrent = { it == 41L },
            handleRequest = { _, _, _ -> throw CancellationException(marker) },
            reportChannelBusy = { _, _ -> error("downstream cancellation must not become a busy response") },
        )
        try {
            owner.dispatch(CtapHidMessage(channelId, 0x10, payload), 41L)
            val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
            assertTrue("configured private writer should contain the fixed cancellation diagnostic", logFile.isFile)
            val output = logFile.readText()
            assertTrue("fixed cancellation label should reach private writer", "Discarded request after its wallet owner was fenced" in output)
            assertTrue("cancellation detail must not reach private writer", marker !in output)
            assertTrue("terminal cleanup must erase the request payload", payload.all { it == 0.toByte() })
            assertTrue("terminal cleanup must erase the channel owner", channelId.all { it == 0.toByte() })
        } finally {
            owner.cancelAll()
            scope.cancel()
        }
    }
}