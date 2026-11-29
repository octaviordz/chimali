package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.Trace
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises candidate lookup trace callbacks through the app's initialized debug writers. */
@RunWith(AndroidJUnit4::class)
class AndroidLookupTraceEnabledProbeTest {
    @Test
    fun pairedAsyncCallbacksReachConfiguredLogcatAndPrivateFile() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertTrue(context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
        val session = "SEC065_T122_TRACE_ENABLED_20261123_${System.nanoTime()}"
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val mapping = apiType("Fido2OperationTraceContext")
        val contextConstructor = mapping.getDeclaredConstructor(String::class.java, java.lang.Integer.TYPE).apply { isAccessible = true }
        val operationContext = contextConstructor.newInstance(session, 73)
        val correlation = mapping.getMethod("getCorrelation").invoke(operationContext)
        val correlationClass = correlation.javaClass
        assertTrue(correlationClass.getMethod("recordLookupCookie", java.lang.Integer.TYPE).invoke(correlation, 109) as Boolean)
        val sinkClass = Class.forName("com.chimali.fido2.util.performance.AndroidLookupTraceEventSink")
        val sink = sinkClass.getField("INSTANCE").get(null)
        val segmentCookie = 149
        assertTrue(correlationClass.getMethod("startSegment", java.lang.Integer.TYPE).invoke(correlation, segmentCookie) as Boolean)

        invokeSink(sinkClass, sink, "mapping", mapping, java.lang.Integer.TYPE, java.lang.Boolean.TYPE, operationContext, 109, true)
        invokeSink(sinkClass, sink, "resumed", mapping, java.lang.Integer.TYPE, java.lang.Long.TYPE, java.lang.Boolean.TYPE, operationContext, segmentCookie, Process.myTid().toLong(), true)
        assertTrue(correlationClass.getMethod("beginSegmentRestore", java.lang.Integer.TYPE).invoke(correlation, segmentCookie) as Boolean)
        invokeSink(sinkClass, sink, "suspended", mapping, java.lang.Integer.TYPE, java.lang.Long.TYPE, java.lang.Boolean.TYPE, operationContext, segmentCookie, Process.myTid().toLong(), true)
        assertTrue(correlationClass.getMethod("finishSegmentRestore", java.lang.Integer.TYPE).invoke(correlation, segmentCookie) as Boolean)
        val recordTerminal = correlationClass.methods.single { it.name == "recordTerminal" && it.parameterTypes.size == 1 }
        val terminalResult = recordTerminal.invoke(correlation, null)
        assertEquals("IMMEDIATE", terminalResult.toString())
        val outcomeType = Class.forName("com.chimali.fido2.util.performance.LookupTraceOutcome")
        val returned = outcomeType.getField("RETURNED").get(null)
        invokeSink(sinkClass, sink, "terminal", mapping, outcomeType, java.lang.Boolean.TYPE, java.lang.Boolean.TYPE, operationContext, returned, true, true)

        val deadline = System.currentTimeMillis() + 5_000
        var appLines = appendedLines(logFile, startingLength, session)
        while (appLines.size < 4 && System.currentTimeMillis() < deadline) {
            Thread.sleep(100)
            appLines = appendedLines(logFile, startingLength, session)
        }
        val logcatLines = instrumentation.readLogcat(session)
        assertEquals("Four events should reach configured private logging", 4, appLines.size)
        assertEquals("Four events should reach configured Logcat", 4, logcatLines.size)
        assertTrue(appLines.any { "event=lookup_mapping" in it && "accepted=true" in it })
        assertTrue(appLines.any { "event=coroutine_resume" in it && "paired=true" in it })
        assertTrue(appLines.any { "event=coroutine_suspend" in it && "paired=true" in it })
        assertTrue(appLines.any { "event=lookup_terminal" in it && "outcome=returned" in it && "complete=true" in it })
        assertFalse((appLines + logcatLines).any { "password=" in it || "seed=" in it || "SEC065_SECRET_" in it })
        val output = appLines.joinToString(System.lineSeparator()) + System.lineSeparator() + "Trace.isEnabled=${Trace.isEnabled()}"
        context.filesDir.resolve(OUTPUT_FILE).writeText(output)
    }

    private fun apiType(simpleName: String) = Class.forName("com.chimali.fido2.util.performance.$simpleName")

    private fun invokeSink(
        sinkClass: Class<*>,
        sink: Any,
        methodName: String,
        contextClass: Class<*>,
        vararg parametersAndValues: Any,
    ) {
        val parameterTypes = parametersAndValues.filterIsInstance<Class<*>>().toTypedArray()
        val values = parametersAndValues.filterNot { it is Class<*> }.toTypedArray()
        val method = sinkClass.getMethod(methodName, contextClass, *parameterTypes).apply { isAccessible = true }
        method.invoke(sink, *values)
    }

    private fun appendedLines(file: File, offset: Long, marker: String): List<String> {
        if (!file.exists() || file.length() <= offset) return emptyList()
        return file.readText().drop(offset.toInt()).lineSequence().filter { marker in it }.toList()
    }

    private fun android.app.Instrumentation.readLogcat(marker: String): List<String> {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 1000 -v brief")
        return ParcelFileDescriptor
            .AutoCloseInputStream(descriptor)
            .bufferedReader()
            .useLines { lines -> lines.filter { marker in it }.toList() }
    }

    private companion object {
        const val OUTPUT_FILE = "sec065-lookup-trace-initializer-async.txt"
    }
}
