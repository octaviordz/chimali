package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothHidDevice
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import io.mockk.slot
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.FileInputStream
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidReportSenderDestinationMatrixT122ProbeTest {
    @Test
    fun fixedMessagesReachConfiguredDestinationsForAllSenderBranches() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val oldSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "SEC065_T122_HID_MATRIX_${System.currentTimeMillis()}"
        val data = marker.encodeToByteArray()
        val callerBefore = data.copyOf()
        val host = mockk<BluetoothDevice>()
        val missingProfileHost = mockk<BluetoothDevice>()
        val noDeviceHid = mockk<BluetoothHidDevice>()
        val successHid = mockk<BluetoothHidDevice>()
        val permissionHid = mockk<BluetoothHidDevice>()
        val successReport = slot<ByteArray>()
        val permissionReport = slot<ByteArray>()
        every { successHid.sendReport(host, FIDO_HID_REPORT_ID, capture(successReport)) } returns true
        every { permissionHid.sendReport(host, FIDO_HID_REPORT_ID, capture(permissionReport)) } throws SecurityException("password=$marker")
        val runId = "SEC065_RUN_HID_MATRIX_${System.currentTimeMillis()}"
        val expected = listOf(
            "sendReport: HID device not available",
            "sendReport: no connected device",
            "sendReport dispatched len=62 success=true",
            "Bluetooth HID report send permission denied",
        )
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val fileStart = logFile.length()
        try {
            Log.i(TEST_TAG, "$runId-BEGIN")
            val sender = BluetoothHidReportSender()
            assertFalse(sender.send(null, missingProfileHost, data))
            assertFalse(sender.send(noDeviceHid, null, data))
            assertTrue(sender.send(successHid, host, data))
            assertFalse(sender.send(permissionHid, host, data))
            Log.i(TEST_TAG, "$runId-END")

            assertArrayEquals(callerBefore, data)
            assertEquals(62, successReport.captured.size)
            assertTrue(successReport.captured.all { it == 0.toByte() })
            assertTrue(permissionReport.captured.all { it == 0.toByte() })
            val logcat = readLogcat(instrumentation, Process.myPid())
            val begin = logcat.lastIndexOf("$runId-BEGIN")
            val end = logcat.indexOf("$runId-END", begin + runId.length + 6)
            assertTrue(begin >= 0)
            assertTrue(end > begin)
            val segment = logcat.substring(begin, end)
            expected.forEach { assertTrue("missing fixed Logcat message: $it", segment.contains(it)) }
            assertFalse("synthetic marker must be absent from Logcat", segment.contains(marker))
            val privateOutput = readFrom(logFile, fileStart)
            assertTrue(privateOutput.contains(expected[0]))
            assertTrue(privateOutput.contains(expected[1]))
            assertTrue(privateOutput.contains(expected[3]))
            assertFalse("DEBUG dispatch must be omitted by the INFO-threshold private writer", privateOutput.contains("sendReport dispatched"))
            assertFalse("synthetic marker must be absent from private storage", privateOutput.contains(marker))
        } finally {
            data.fill(0)
            callerBefore.fill(0)
            Logger.setMinSeverity(oldSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation, pid: Int): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        val all = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
        return all.lineSequence().filter { it.contains(" $pid ") }.joinToString("\n")
    }

    private fun readFrom(file: File, start: Long): String {
        if (!file.exists() || file.length() <= start) return ""
        FileInputStream(file).use { input ->
            input.skip(start)
            ByteArrayOutputStream().use { output ->
                input.copyTo(output)
                return output.toString(Charsets.UTF_8.name())
            }
        }
    }

    private companion object {
        const val TEST_TAG = "SEC065-HID-MATRIX"
    }
}
