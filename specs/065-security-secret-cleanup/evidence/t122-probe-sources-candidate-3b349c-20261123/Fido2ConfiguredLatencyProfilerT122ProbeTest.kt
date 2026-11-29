package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.util.performance.LatencyOperation
import com.chimali.fido2.util.performance.LatencyProfiler
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class Fido2ConfiguredLatencyProfilerT122ProbeTest {
    @Test
    fun initializerConfiguredLogcatCapturesFixedLatencyFields() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        try {
            val before = readLogcat(instrumentation)
            LatencyProfiler.start(LatencyOperation.MAKE_CREDENTIAL)
            LatencyProfiler.end(LatencyOperation.MAKE_CREDENTIAL, responseAccepted = true)
            val after = readLogcat(instrumentation)
            val pid = Process.myPid().toString()
            val expectedLine = after.lineSequence().firstOrNull { line ->
                line.contains(" $pid ") && line.contains("[NFR-PERF-030][local-handoff] MakeCredential =")
            }
            assertTrue("Configured Logcat must capture the fixed latency operation and timing fields", expectedLine != null)
            assertFalse("No synthetic marker may appear in this process's latency diagnostic", after.lineSequence().filter { it.contains(" $pid ") }.any { it.contains("T122_SYNTHETIC_LATENCY_SECRET_MARKER") })
            assertFalse("The expected source diagnostic must not already exist in the baseline snapshot", before.lineSequence().any { it.contains(" $pid ") && it.contains("[NFR-PERF-030][local-handoff] MakeCredential =") })
        } finally {
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
