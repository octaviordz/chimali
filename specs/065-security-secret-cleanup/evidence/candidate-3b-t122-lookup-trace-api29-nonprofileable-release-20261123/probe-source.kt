package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.Build
import android.os.Bundle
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

/** Checks the candidate's non-debuggable API 29 trace-disabled branch via ordinary R8 mappings. */
@RunWith(AndroidJUnit4::class)
class AndroidLookupTraceApi29ReleaseDispositionT122ProbeTest {
    @Test
    fun api29NonProfileableReleaseSkipsCorrelationWhenTracingIsDisabled() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertEquals(0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        assertEquals(29, Build.VERSION.SDK_INT)
        assertFalse("Tracing is disabled for the non-debuggable API 29 target", Trace.isEnabled())

        val session = "SEC065_T122_R8_LOOKUP_DISABLED_${System.nanoTime()}"
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val offset = if (logFile.exists()) logFile.length() else 0L

        // These are the unmodified production mappings from the candidate's diagnosticRelease build.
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
        assertFalse("Tracing remains disabled after the section", Trace.isEnabled())

        val privateLines = appendedLines(logFile, offset, session)
        assertTrue("No lookup correlation records are emitted when tracing is disabled", privateLines.isEmpty())
        val processLogcat = readProcessLogcat(instrumentation)
        assertFalse("No lookup correlation marker reaches process Logcat", processLogcat.contains(session))

        val summary = listOf("Trace.isEnabled=false", "private_correlation_records=0", "process_marker_present=false")
            .joinToString(System.lineSeparator())
        context.filesDir.resolve(OUTPUT_FILE).writeText(summary)
        instrumentation.sendStatus(
            0,
            Bundle().apply {
                putString("stream", "SEC065_API29_TRACE_DISABLED_BEGIN${System.lineSeparator()}$summary${System.lineSeparator()}SEC065_API29_TRACE_DISABLED_END")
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

    private fun appendedLines(file: File, offset: Long, marker: String): List<String> =
        if (!file.exists() || file.length() <= offset) emptyList()
        else file.readText().drop(offset.toInt()).lineSequence().filter { marker in it }.toList()

    private fun readProcessLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val OUTPUT_FILE = "sec065-r8-lookup-trace-api29-disabled.txt"
    }
}
