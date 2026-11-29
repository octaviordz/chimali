package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.Build
import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.Trace
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.lang.reflect.InvocationTargetException
import java.lang.reflect.Method
import kotlin.coroutines.Continuation
import kotlin.coroutines.CoroutineContext
import kotlin.coroutines.intrinsics.COROUTINE_SUSPENDED
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.suspendCancellableCoroutine
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises the candidate's R8-mapped lookup trace path on API 29 while Android tracing is active. */
@RunWith(AndroidJUnit4::class)
class AndroidLookupTraceApi29EnabledT122ProbeTest {
    @Test
    fun api29TraceEnabledReleaseEmitsLookupCorrelation() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertEquals(0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        assertEquals(29, Build.VERSION.SDK_INT)
        assertTrue("Android tracing must be active before the non-debuggable section", Trace.isEnabled())

        val session = "SEC065_T122_R8_LOOKUP_ENABLED_${System.nanoTime()}"
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val offset = if (logFile.exists()) logFile.length() else 0L

        // Ordinary candidate R8 mappings, with no test-only keep rule for the production classes.
        val operationClass = Class.forName("a11") // Fido2OperationTraceContext
        val operation = operationClass.getDeclaredConstructor(String::class.java, java.lang.Integer.TYPE)
            .apply { isAccessible = true }
            .newInstance(session, 73) as CoroutineContext
        val traceClass = Class.forName("ma2") // PerformanceTrace
        val trace = traceClass.getField("a").get(null)
        val section = traceClass.getDeclaredMethod(
            "a",
            String::class.java,
            Class.forName("kotlin.jvm.functions.Function1"),
            Continuation::class.java,
        ).apply { isAccessible = true }

        val result = runBlocking(operation) {
            invokeMappedSection(section, trace, "Fido2.Registration.SettingsLookup")
        }
        assertEquals("synthetic-result", result)
        assertTrue("Tracing must remain active through the mapped section", Trace.isEnabled())

        val privateLines = waitForLines(logFile, offset, session)
        val processLogcat = readProcessLogcat(instrumentation, session)
        val allLines = privateLines + processLogcat
        assertTrue("lookup mapping is logged", allLines.any { "event=lookup_mapping" in it && "accepted=true" in it })
        assertTrue("coroutine resume is logged", allLines.any { "event=coroutine_resume" in it && "paired=true" in it })
        assertTrue("coroutine suspend is logged", allLines.any { "event=coroutine_suspend" in it && "paired=true" in it })
        assertTrue("returned terminal is logged", allLines.any { "event=lookup_terminal" in it && "outcome=returned" in it && "complete=true" in it })
        assertFalse("synthetic secret markers are absent", allLines.any { "password=" in it || "seed=" in it || "SEC065_SECRET_" in it })

        val summary = (privateLines + "process_logcat_records=${processLogcat.size}").joinToString(System.lineSeparator())
        context.filesDir.resolve(OUTPUT_FILE).writeText(summary)
        instrumentation.sendStatus(
            0,
            android.os.Bundle().apply {
                putString("stream", "SEC065_API29_TRACE_ENABLED_BEGIN${System.lineSeparator()}$summary${System.lineSeparator()}SEC065_API29_TRACE_ENABLED_END")
            },
        )
    }

    private suspend fun invokeMappedSection(method: Method, receiver: Any, name: String): Any? =
        suspendCancellableCoroutine { continuation ->
            val block: suspend () -> String = { "synthetic-result" }
            try {
                val returned = method.invoke(receiver, name, block, continuation)
                if (returned !== COROUTINE_SUSPENDED) continuation.resumeWith(Result.success(returned))
            } catch (exception: InvocationTargetException) {
                continuation.resumeWith(Result.failure(exception.targetException))
            } catch (exception: Throwable) {
                continuation.resumeWith(Result.failure(exception))
            }
        }

    private fun waitForLines(file: File, offset: Long, marker: String): List<String> {
        repeat(30) {
            val lines = appendedLines(file, offset, marker)
            if (lines.any { "event=lookup_terminal" in it }) return lines
            Thread.sleep(100)
        }
        return appendedLines(file, offset, marker)
    }

    private fun appendedLines(file: File, offset: Long, marker: String): List<String> =
        if (!file.exists() || file.length() <= offset) emptyList()
        else file.readText().drop(offset.toInt()).lineSequence().filter { marker in it }.toList()

    private fun readProcessLogcat(instrumentation: android.app.Instrumentation, marker: String): List<String> {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor)
            .bufferedReader()
            .useLines { lines -> lines.filter { marker in it }.toList() }
    }

    private companion object {
        const val OUTPUT_FILE = "sec065-r8-lookup-trace-api29-enabled.txt"
    }
}
