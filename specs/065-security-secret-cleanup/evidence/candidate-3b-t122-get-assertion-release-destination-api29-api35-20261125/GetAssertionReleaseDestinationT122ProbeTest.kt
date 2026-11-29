package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.koin.core.context.GlobalContext
import java.io.RandomAccessFile

@RunWith(AndroidJUnit4::class)
class GetAssertionReleaseDestinationT122ProbeTest {
    @Test
    fun invalidRequestUsesConfiguredPrivateWriterAndDoesNotReachLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val pid = Process.myPid().toString()
        val expected = "GetAssertion rejected an invalid parameter"
        val before = readLogcat(instrumentation).lineSequence().count { it.contains(" $pid ") && it.contains(expected) }
        val marker = "synthetic-t122-get-assertion-release-private-marker-${SystemClock.elapsedRealtime()}"
        // An empty CBOR map followed by marker bytes is malformed due to trailing data. The decoder
        // rejects it without putting request bytes or parser details in the handler diagnostic.
        val request = byteArrayOf(0xA0.toByte()) + marker.encodeToByteArray()
        try {
            val handler = GlobalContext.get().get<Ctap2GetAssertionHandler>()
            runBlocking { handler.handleRaw(request, null) }

            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var appended = readAppended(logFile, startingLength)
            while (!appended.contains(expected) && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                appended = readAppended(logFile, startingLength)
            }
            assertTrue("Fixed diagnostic should reach the configured app-private writer", appended.contains(expected))
            assertFalse("Raw request marker must not reach the private diagnostic file", appended.contains(marker))
            assertFalse("Raw request marker must not reach process Logcat", readLogcat(instrumentation).contains(marker))
            val afterCount = readLogcat(instrumentation).lineSequence().count { it.contains(" $pid ") && it.contains(expected) }
            assertEquals("Release diagnostics must stay out of process Logcat", before, afterCount)
            Log.i("T122_SEC065", "PRIVATE_FILE fixed_message_present=true raw_marker_absent=true app_logcat_message_delta=0")
        } finally {
            request.fill(0)
        }
    }

    private fun readAppended(file: java.io.File, startingLength: Long): String {
        if (!file.exists()) return ""
        val offset = if (file.length() < startingLength) 0L else startingLength
        return RandomAccessFile(file, "r").use { input ->
            input.seek(offset)
            ByteArray(input.length().toInt() - offset.toInt()).also(input::readFully).decodeToString()
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}



