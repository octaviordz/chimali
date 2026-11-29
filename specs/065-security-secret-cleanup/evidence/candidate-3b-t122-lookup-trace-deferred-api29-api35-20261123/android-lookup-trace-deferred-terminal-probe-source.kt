package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.Trace
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.lang.reflect.Proxy
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Verifies terminal diagnostics wait for the paired suspend callback. */
@RunWith(AndroidJUnit4::class)
class AndroidLookupTraceDeferredTerminalProbeTest {
    @Test
    fun terminalDiagnosticFollowsDeferredSuspendCallback() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertTrue(context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
        val session = "SEC065_T122_LOOKUP_DEFERRED_${System.nanoTime()}"
        val file = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val offset = if (file.exists()) file.length() else 0L
        val contextClass = apiType("Fido2OperationTraceContext")
        val operation = contextClass.getDeclaredConstructor(String::class.java, java.lang.Integer.TYPE)
            .apply { isAccessible = true }
            .newInstance(session, 73)
        val correlation = contextClass.getMethod("getCorrelation").invoke(operation)
        val correlationClass = correlation.javaClass
        val lookupCookie = 109
        val segmentCookie = 149
        assertTrue(correlationClass.getMethod("recordLookupCookie", java.lang.Integer.TYPE).invoke(correlation, lookupCookie) as Boolean)
        assertTrue(correlationClass.getMethod("startSegment", java.lang.Integer.TYPE).invoke(correlation, segmentCookie) as Boolean)

        val sinkClass = Class.forName("com.chimali.fido2.util.performance.AndroidLookupTraceEventSink")
        val sink = sinkClass.getField("INSTANCE").get(null)
        invokeSink(sinkClass, sink, "mapping", contextClass, java.lang.Integer.TYPE, java.lang.Boolean.TYPE, operation, lookupCookie, true)
        invokeSink(sinkClass, sink, "resumed", contextClass, java.lang.Integer.TYPE, java.lang.Long.TYPE, java.lang.Boolean.TYPE, operation, segmentCookie, Process.myTid().toLong(), true)
        assertTrue(correlationClass.getMethod("beginSegmentRestore", java.lang.Integer.TYPE).invoke(correlation, segmentCookie) as Boolean)

        val outcomeClass = Class.forName("com.chimali.fido2.util.performance.LookupTraceOutcome")
        val returned = outcomeClass.getField("RETURNED").get(null)
        val function0 = Class.forName("kotlin.jvm.functions.Function0")
        val callback = Proxy.newProxyInstance(function0.classLoader, arrayOf(function0)) { _, method, _ ->
            if (method.name == "invoke") {
                invokeSink(sinkClass, sink, "terminal", contextClass, outcomeClass, java.lang.Boolean.TYPE, java.lang.Boolean.TYPE, operation, returned, true, true)
            }
            null
        }
        val recordTerminal = correlationClass.methods.single { it.name == "recordTerminal" && it.parameterTypes.size == 1 }
        assertEquals("DEFERRED", recordTerminal.invoke(correlation, callback).toString())
        invokeSink(sinkClass, sink, "suspended", contextClass, java.lang.Integer.TYPE, java.lang.Long.TYPE, java.lang.Boolean.TYPE, operation, segmentCookie, Process.myTid().toLong(), true)
        assertTrue(correlationClass.getMethod("finishSegmentRestore", java.lang.Integer.TYPE).invoke(correlation, segmentCookie) as Boolean)

        val deadline = System.currentTimeMillis() + 5_000
        var appLines = appendedLines(file, offset, session)
        while (appLines.size < 4 && System.currentTimeMillis() < deadline) {
            Thread.sleep(100)
            appLines = appendedLines(file, offset, session)
        }
        val logcatLines = instrumentation.readLogcat(session)
        assertEquals(4, appLines.size)
        assertEquals(4, logcatLines.size)
        val ordered = listOf("event=lookup_mapping", "event=coroutine_resume", "event=coroutine_suspend", "event=lookup_terminal")
        val appPositions = ordered.map { expected -> appLines.indexOfFirst { expected in it } }
        val logcatPositions = ordered.map { expected -> logcatLines.indexOfFirst { expected in it } }
        assertTrue(appPositions.all { it >= 0 } && appPositions.zipWithNext().all { (a, b) -> a < b })
        assertTrue(logcatPositions.all { it >= 0 } && logcatPositions.zipWithNext().all { (a, b) -> a < b })
        assertFalse((appLines + logcatLines).any { "password=" in it || "seed=" in it || "SEC065_SECRET_" in it })
        val output = appLines + "LOGCAT_BEGIN" + logcatLines + "Trace.isEnabled=${Trace.isEnabled()}"
        context.filesDir.resolve(OUTPUT_FILE).writeText(output.joinToString(System.lineSeparator()))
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
        val fd = uiAutomation.executeShellCommand("logcat -d -t 1500 -v brief")
        return ParcelFileDescriptor.AutoCloseInputStream(fd).bufferedReader().useLines { lines ->
            lines.filter { marker in it }.toList()
        }
    }

    private companion object {
        const val OUTPUT_FILE = "sec065-lookup-deferred-terminal.txt"
    }
}
