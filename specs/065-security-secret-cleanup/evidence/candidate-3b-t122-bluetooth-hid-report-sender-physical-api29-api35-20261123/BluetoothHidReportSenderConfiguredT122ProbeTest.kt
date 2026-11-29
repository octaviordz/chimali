package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothHidDevice
import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import io.mockk.every
import io.mockk.mockk
import io.mockk.slot
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class BluetoothHidReportSenderConfiguredT122ProbeTest {
    @Test
    fun syntheticProviderFailureUsesFixedDiagnosticAndClearsStagedReport() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "SEC065_T122_HID_PROVIDER_EXCEPTION_MARKER_17F3"
        val hid = mockk<BluetoothHidDevice>()
        val device = mockk<BluetoothDevice>()
        val reportSlot = slot<ByteArray>()
        every { hid.sendReport(device, FIDO_HID_REPORT_ID, capture(reportSlot)) } throws IllegalStateException(marker)
        val input = byteArrayOf(0x11, 0x22, 0x33)
        val before = readLogcat(instrumentation)
        val pid = Process.myPid().toString()
        val expected = "Bluetooth HID report send failed"
        try {
            assertFalse(BluetoothHidReportSender().send(hid, device, input))
            assertArrayEquals(byteArrayOf(0x11, 0x22, 0x33), input)
            assertTrue("staged report must be erased", reportSlot.captured.all { it == 0.toByte() })
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed permission-independent failure diagnostic must reach Logcat", lines.any { it.contains(expected) })
            assertFalse("provider exception marker must not reach Logcat", lines.any { it.contains(marker) })
            assertFalse("diagnostic must be newly emitted", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
