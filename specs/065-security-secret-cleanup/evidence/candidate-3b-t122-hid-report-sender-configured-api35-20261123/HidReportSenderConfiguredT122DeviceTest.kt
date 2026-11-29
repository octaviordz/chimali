package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.io.IOException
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
class HidReportSenderConfiguredT122DeviceTest {
    @Test
    fun driverFailureIsSanitizedInInitializerConfiguredWriters() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_HID_DRIVER_SECRET_20261123_79B2"
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)
        val sender = HidReportSender(
            scope = scope,
            dispatcher = { Dispatchers.Unconfined },
            sessionGeneration = { 31L },
            sendReport = { _, _ -> throw IOException(marker) },
            reportAccepted = { _, _ -> },
            reportPaceDelayMillis = 0,
        )
        try {
            sender.start(31L)
            val accepted = sender.enqueueAndAwait(listOf(byteArrayOf(0x11, 0x22, 0x33)), 31L)
            assertFalse("synthetic driver failure should reject delivery", accepted)
            sender.stop(31L)
            val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
            assertTrue("configured private writer should contain the fixed failure label", logFile.isFile)
            val output = logFile.readText()
            assertTrue("fixed HID failure label should reach the private writer", "Failed to send HID report" in output)
            assertTrue("synthetic driver detail must not reach the private writer", marker !in output)
        } finally {
            sender.stop(31L)
            scope.cancel()
        }
    }
}
