package com.chimali.core.common

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class BuildVariantConfiguredT122ProbeTest {
    @Test
    fun reflectionFailureDiagnosticUsesConfiguredLogcatWithoutThrowableDetails() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "synthetic-t122-activity-thread-reflection-detail"
        try {
            val before = readLogcat(instrumentation)
            assertFalse(determineAndroidDebugFlag { throw ClassNotFoundException(marker) })
            val expected = "Failed to determine build variant via reflection: ActivityThread class not found"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            assertTrue("BuildVariant diagnostic must reach process Logcat", after.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
            assertFalse("Synthetic reflection detail must not reach process Logcat", after.lineSequence().filter { it.contains(" $pid ") }.any { it.contains(marker) })
            assertFalse("Diagnostic must be new to this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}