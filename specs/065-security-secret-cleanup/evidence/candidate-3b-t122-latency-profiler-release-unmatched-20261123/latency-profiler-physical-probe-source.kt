package com.chimali.security

import android.os.ParcelFileDescriptor
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.util.performance.LatencyOperation
import com.chimali.fido2.util.performance.LatencyProfiler
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Temporary physical-device probe for the configured debug Logcat destination. */
@RunWith(AndroidJUnit4::class)
class LatencyProfilerPhysicalDiagnosticProbeTest {
    @Test
    fun successfulTimingEmitsOnlyTheFixedOperationLabelToConfiguredLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val before = instrumentation.readLogcat()
        val beforeCount = before.count { it.contains(MESSAGE_PREFIX) }

        LatencyProfiler.start(LatencyOperation.MAKE_CREDENTIAL)
        Thread.sleep(25)
        val elapsed = LatencyProfiler.end(LatencyOperation.MAKE_CREDENTIAL, responseAccepted = true)

        assertTrue("Measured interval should be non-negative", elapsed >= 0L)
        val deadline = System.currentTimeMillis() + 5_000
        var current = instrumentation.readLogcat()
        while (current.count { it.contains(MESSAGE_PREFIX) } <= beforeCount && System.currentTimeMillis() < deadline) {
            Thread.sleep(100)
            current = instrumentation.readLogcat()
        }
        val emitted = current.filter { it.contains(MESSAGE_PREFIX) }.drop(beforeCount)
        assertTrue("Configured Logcat writer must receive the timing record", emitted.isNotEmpty())
        assertTrue("Only the fixed operation label and timing fields may be emitted", emitted.all { "MakeCredential = " in it })
        assertTrue("No synthetic payload marker should be emitted", emitted.none { "SEC065_" in it })
        InstrumentationRegistry
            .getInstrumentation()
            .targetContext
            .filesDir
            .resolve("security-audit-latency-profiler-logcat.txt")
            .writeText(emitted.first())
    }

    private fun android.app.Instrumentation.readLogcat(): List<String> {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 500 -v brief")
        return ParcelFileDescriptor
            .AutoCloseInputStream(descriptor)
            .bufferedReader()
            .useLines { it.toList() }
    }

    private companion object {
        const val MESSAGE_PREFIX = "[NFR-PERF-030][local-handoff]"
    }
}
