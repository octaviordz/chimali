package com.chimali.fido2.data.transport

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
class BleNotificationWriterConfiguredT122DeviceTest {
    @Test
    fun initiationAndAcknowledgementFailuresUseFixedConfiguredDiagnostics() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_BLE_NOTIFICATION_FAILURE_DETAIL_20261123"
        val initiationFixed = "BleNotificationWriter: GATT notification initiation failed"
        val acknowledgementFixed = "BleNotificationWriter: GATT notification send failed — stalling session"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val initiationStalled = CompletableDeferred<Long>()
        val initiationWriter =
            BleNotificationWriter(
                scope = this,
                sendGattNotification = { _, _ -> throw SecurityException(marker) },
                onSessionStalled = { generation -> initiationStalled.complete(generation); Unit },
            )

        assertTrue(initiationWriter.enqueue(byteArrayOf(0x83.toByte(), 0x01), false, 29L))
        assertTrue("initiation failure should stall the session", withTimeout(2_000) { initiationStalled.await() } == 29L)

        val acknowledgementStalled = CompletableDeferred<Long>()
        val initiated = CompletableDeferred<Unit>()
        val acknowledgementWriter =
            BleNotificationWriter(
                scope = this,
                sendGattNotification = { _, _ ->
                    initiated.complete(Unit)
                    true
                },
                onSessionStalled = { generation -> acknowledgementStalled.complete(generation); Unit },
            )
        assertTrue(acknowledgementWriter.enqueue(byteArrayOf(0x83.toByte(), 0x02), false, 35L))
        withTimeout(2_000) { initiated.await() }
        acknowledgementWriter.onNotificationSent(success = false)
        assertTrue("failed acknowledgment should stall the session", acknowledgementStalled.await() == 35L)

        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed initiation diagnostic should reach private writer", initiationFixed in output)
        assertTrue("fixed acknowledgment diagnostic should reach private writer", acknowledgementFixed in output)
        assertFalse("synthetic platform exception detail must not reach private writer", marker in output)
    }
}
