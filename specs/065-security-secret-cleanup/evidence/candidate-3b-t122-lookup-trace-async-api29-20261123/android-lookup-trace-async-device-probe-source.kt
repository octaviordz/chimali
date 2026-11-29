package com.chimali.fido2.util.performance

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.Trace
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.util.logging.PrivacyScrubbingLogWriter
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidLookupTraceAsyncT122DeviceProbeTest {
    @Test
    fun resumedAndSuspendedEmitFixedCorrelationFields() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val processSession = "SEC065_T122_ASYNC_TRACE_20261123_R1_F1A7"
        val previousWriters = Logger.mutableConfig.logWriterList
        val previousSeverity = Logger.mutableConfig.minSeverity
        val traceEnabled = Trace.isEnabled()
        try {
            Logger.setMinSeverity(Severity.Verbose)
            Logger.setLogWriters(PrivacyScrubbingLogWriter(LogcatWriter()))

            val operationContext = Fido2OperationTraceContext(processSession, 73)
            assertTrue(operationContext.correlation.recordLookupCookie(109))
            val segmentCookie = 149
            assertTrue(operationContext.correlation.startSegment(segmentCookie))
            AndroidLookupTraceEventSink.resumed(
                operationContext,
                segmentCookie,
                Process.myTid().toLong(),
                paired = true,
            )
            assertTrue(operationContext.correlation.beginSegmentRestore(segmentCookie))
            AndroidLookupTraceEventSink.suspended(
                operationContext,
                segmentCookie,
                Process.myTid().toLong(),
                paired = true,
            )
            assertTrue(operationContext.correlation.finishSegmentRestore(segmentCookie))
            assertTrue(operationContext.correlation.recordTerminal() == LookupTraceCorrelation.TerminalResult.IMMEDIATE)
            AndroidLookupTraceEventSink.terminal(
                operationContext,
                LookupTraceOutcome.RETURNED,
                valid = true,
                complete = operationContext.correlation.isComplete(),
            )

            val deadline = System.currentTimeMillis() + 5_000
            var emitted = instrumentation.readLogcat(processSession).filter { processSession in it }
            while (emitted.size < 3 && System.currentTimeMillis() < deadline) {
                Thread.sleep(100)
                emitted = instrumentation.readLogcat(processSession).filter { processSession in it }
            }
            assertTrue("Expected resume, suspend, and terminal records", emitted.size == 3)
            assertTrue("Resume must use fixed callback fields", emitted.any { "event=coroutine_resume" in it && "segment_cookie=$segmentCookie" in it && "paired=true" in it })
            assertTrue("Suspend must use fixed callback fields", emitted.any { "event=coroutine_suspend" in it && "segment_cookie=$segmentCookie" in it && "paired=true" in it })
            assertTrue("Terminal must preserve fixed outcome and completion fields", emitted.any { "event=lookup_terminal" in it && "outcome=returned" in it && "complete=true" in it })
            assertTrue("No credential or key marker should be present", emitted.none { "password=" in it || "seed=" in it || "SEC065_SECRET_" in it })
            context.filesDir.resolve(OUTPUT_FILE).writeText(emitted.joinToString(System.lineSeparator()))
            context.filesDir.resolve(TRACE_STATE_FILE).writeText("Trace.isEnabled=$traceEnabled")
        } finally {
            Logger.setLogWriters(previousWriters)
            Logger.setMinSeverity(previousSeverity)
        }
    }

    private fun android.app.Instrumentation.readLogcat(marker: String): List<String> {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 1000 -v brief")
        return ParcelFileDescriptor
            .AutoCloseInputStream(descriptor)
            .bufferedReader()
            .useLines { lines -> lines.filter { marker in it }.toList() }
    }

    private companion object {
        const val OUTPUT_FILE = "sec065-lookup-trace-async-logcat.txt"
        const val TRACE_STATE_FILE = "sec065-lookup-trace-async-state.txt"
    }
}
