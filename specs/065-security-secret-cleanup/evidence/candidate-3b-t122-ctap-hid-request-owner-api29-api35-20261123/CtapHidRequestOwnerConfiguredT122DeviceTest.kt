package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.CtapHidMessage
import java.io.File
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CtapHidRequestOwnerConfiguredT122DeviceTest {
    @Test
    fun handlerFailureUsesFixedConfiguredDiagnosticAndErasesRequest() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_CTAPHID_FAILURE_SECRET_20261123_21C7"
        val payload = marker.toByteArray()
        val channelId = byteArrayOf(0x10, 0x20, 0x30, 0x40)
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val owner = CtapHidRequestOwner(
            scope = scope,
            dispatcher = { Dispatchers.Unconfined },
            monotonicNanos = { 17L },
            isSessionCurrent = { it == 29L },
            handleRequest = { _, _, _ -> throw IllegalStateException(marker) },
            reportChannelBusy = { _, _ -> error("handler failure must not become a busy response") },
        )
        try {
            owner.dispatch(CtapHidMessage(channelId, 0x10, payload), 29L)
            val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
            assertTrue("configured private writer should contain the fixed CTAPHID failure", logFile.isFile)
            val output = logFile.readText()
            assertTrue("fixed failure label should reach private writer", "CTAPHID request handler failed" in output)
            assertTrue("exception detail must not reach private writer", marker !in output)
            assertTrue("handler failure must erase the request payload", payload.all { it == 0.toByte() })
            assertTrue("terminal request cleanup must erase the channel owner", channelId.all { it == 0.toByte() })
        } finally {
            owner.cancelAll()
            scope.cancel()
        }
    }
}
