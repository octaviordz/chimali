package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises cancellation and failure terminal output through initialized application writers. */
@RunWith(AndroidJUnit4::class)
class AndroidLookupTraceOutcomeProbeTest {
    @Test
    fun cancelledAndFailedTerminalDiagnosticsReachConfiguredWriters() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertTrue(context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
        val session = "SEC065_T122_LOOKUP_TERMINAL_${System.nanoTime()}"
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val contextClass = apiType("Fido2OperationTraceContext")
        val constructor = contextClass.getDeclaredConstructor(String::class.java, java.lang.Integer.TYPE).apply { isAccessible = true }
        val sinkClass = Class.forName("com.chimali.fido2.util.performance.AndroidLookupTraceEventSink")
        val sink = sinkClass.getField("INSTANCE").get(null)
        val outcomeClass = Class.forName("com.chimali.fido2.util.performance.LookupTraceOutcome")
        val lookupCookie = 109
        val cases = listOf("CANCELLED" to 73, "FAILED" to 74)
        for ((label, operationCookie) in cases) {
            val operationContext = constructor.newInstance(session, operationCookie)
            val correlation = contextClass.getMethod("getCorrelation").invoke(operationContext)
            assertTrue(correlation.javaClass.getMethod("recordLookupCookie", java.lang.Integer.TYPE).invoke(correlation, lookupCookie) as Boolean)
            invokeSink(sinkClass, sink, "mapping", contextClass, java.lang.Integer.TYPE, java.lang.Boolean.TYPE, operationContext, lookupCookie, true)
            val outcome = outcomeClass.getField(label).get(null)
            invokeSink(sinkClass, sink, "terminal", contextClass, outcomeClass, java.lang.Boolean.TYPE, java.lang.Boolean.TYPE, operationContext, outcome, true, true)
        }

        val deadline = System.currentTimeMillis() + 5_000
        var appLines = appendedLines(logFile, startingLength, session)
        while (appLines.size < 4 && System.currentTimeMillis() < deadline) {
            Thread.sleep(100)
            appLines = appendedLines(logFile, startingLength, session)
        }
        val logcatLines = instrumentation.readLogcat(session)
        assertEquals("Both mappings and terminal outcomes reach private logging", 4, appLines.size)
        assertEquals("Both mappings and terminal outcomes reach Logcat", 4, logcatLines.size)
        assertTrue(appLines.any { "event=lookup_terminal" in it && "outcome=cancelled" in it && "valid=true complete=true" in it })
        assertTrue(appLines.any { "event=lookup_terminal" in it && "outcome=failed" in it && "valid=true complete=true" in it })
        assertFalse((appLines + logcatLines).any { "password=" in it || "seed=" in it || "SEC065_SECRET_" in it })
        context.filesDir.resolve(OUTPUT_FILE).writeText((appLines + "LOGCAT_BEGIN" + logcatLines + "Trace.isEnabled=${android.os.Trace.isEnabled()}").joinToString(System.lineSeparator()))
    }

    private fun apiType(simpleName: String) = Class.forName("com.chimali.fido2.util.performance.$simpleName")

    private fun invokeSink(sinkClass: Class<*>, sink: Any, name: String, contextClass: Class<*>, vararg typesAndValues: Any) {
        val types = typesAndValues.filterIsInstance<Class<*>>().toTypedArray()
        val values = typesAndValues.filterNot { it is Class<*> }.toTypedArray()
        sinkClass.getMethod(name, contextClass, *types).apply { isAccessible = true }.invoke(sink, *values)
    }

    private fun appendedLines(file: File, offset: Long, marker: String): List<String> =
        if (!file.exists() || file.length() <= offset) emptyList()
        else file.readText().drop(offset.toInt()).lineSequence().filter { marker in it }.toList()

    private fun android.app.Instrumentation.readLogcat(marker: String): List<String> {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 1000 -v brief")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().useLines { lines ->
            lines.filter { marker in it }.toList()
        }
    }

    private companion object {
        const val OUTPUT_FILE = "sec065-lookup-terminal-outcomes.txt"
    }
}
