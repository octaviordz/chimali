package com.chimali.core.common.t122

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.common.determineAndroidDebugFlag
import androidx.test.platform.app.InstrumentationRegistry
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class BuildVariantAccessDeniedT122ProbeTest {
    @Test
    fun inaccessibleSyntheticActivityThreadEmitsFixedAccessDeniedDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val before = readLogcat(instrumentation)
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        try {
            assertFalse(determineAndroidDebugFlag { throw IllegalAccessException("SEC065_T122 synthetic access marker") })
            val expected = "Failed to determine build variant via reflection: access denied"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val processLines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed access-denied diagnostic must reach Logcat", processLines.any { it.contains(expected) })
            assertFalse("synthetic access marker must not reach Logcat", processLines.any { it.contains("SEC065_T122 synthetic access marker") })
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
