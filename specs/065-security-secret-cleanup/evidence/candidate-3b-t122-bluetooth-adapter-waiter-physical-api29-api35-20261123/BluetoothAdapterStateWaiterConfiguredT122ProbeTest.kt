package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class BluetoothAdapterStateWaiterConfiguredT122ProbeTest {
    @Test
    fun permissionFailureUsesFixedConfiguredDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "SEC065_T122_ADAPTER_PERMISSION_MARKER_74BD"
        val expected = "registerApp: Failed to query Bluetooth state (permission denied)"
        val pid = Process.myPid().toString()
        val before = readLogcat(instrumentation)
        try {
            val result = kotlinx.coroutines.runBlocking {
                BluetoothAdapterStateWaiter { throw SecurityException(marker) }.waitForBluetoothToTurnOn()
            }
            assertEquals(BluetoothAdapter.ERROR, result)
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed adapter permission diagnostic must reach Logcat", lines.any { it.contains(expected) })
            assertFalse("synthetic permission detail must not reach Logcat", lines.any { it.contains(marker) })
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
