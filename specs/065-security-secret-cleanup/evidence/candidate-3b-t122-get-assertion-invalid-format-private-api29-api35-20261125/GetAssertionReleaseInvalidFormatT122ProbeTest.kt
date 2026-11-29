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
class GetAssertionReleaseInvalidFormatT122ProbeTest {
    @Test
    fun invalidAllowListUsesConfiguredPrivateWriterAndDoesNotReachLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val pid = Process.myPid().toString()
        val expected = "GetAssertion failed with a FIDO2 error"
        val before = readLogcat(instrumentation).lineSequence().count { it.contains(" $pid ") && it.contains(expected) }
        val marker = "synthetic-t122-invalid-allowlist-${SystemClock.elapsedRealtime()}.example.invalid"
        val request = requestWithInvalidAllowList(marker)
        try {
            val handler = GlobalContext.get().get<Ctap2GetAssertionHandler>()
            runBlocking { handler.handleRaw(request, null) }

            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var appended = readAppended(logFile, startingLength)
            while (!appended.contains(expected) && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                appended = readAppended(logFile, startingLength)
            }
            assertTrue("Fixed FIDO2 error label should reach app-private output", appended.contains(expected))
            assertFalse("Synthetic RP marker must not reach the private diagnostic file", appended.contains(marker))
            val afterLogcat = readLogcat(instrumentation)
            assertFalse("Synthetic RP marker must not reach process Logcat", afterLogcat.contains(marker))
            val afterCount = afterLogcat.lineSequence().count { it.contains(" $pid ") && it.contains(expected) }
            assertEquals("Release diagnostic must stay out of process Logcat", before, afterCount)
            Log.i("T122_SEC065", "PRIVATE_FILE invalid_format_fixed_label=true raw_marker_absent=true app_logcat_message_delta=0")
        } finally {
            request.fill(0)
        }
    }

    private fun requestWithInvalidAllowList(rpId: String): ByteArray {
        val rpBytes = rpId.encodeToByteArray()
        require(rpBytes.size < 256)
        val rpLength =
            if (rpBytes.size < 24) {
                byteArrayOf((0x60 + rpBytes.size).toByte())
            } else {
                byteArrayOf(0x78, rpBytes.size.toByte())
            }
        return byteArrayOf(0xA3.toByte(), 0x01) +
            rpLength + rpBytes +
            byteArrayOf(0x02, 0x58, 0x20) + ByteArray(32) +
            byteArrayOf(0x03, 0x00)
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
