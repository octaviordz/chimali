package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.Bundle
import android.os.ParcelFileDescriptor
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

/** Calls the production suspend trace section via the candidate's ordinary R8 mapping. */
@RunWith(AndroidJUnit4::class)
class AndroidLookupTraceR8MappedReleaseProbeTest {
    @Test
    fun minifiedLookupSectionWritesAndPairsAsyncMarkers() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertEquals(0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        val session = "SEC065_T122_R8_LOOKUP_${System.nanoTime()}"
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val offset = if (logFile.exists()) logFile.length() else 0L

        // These names are from this exact diagnosticRelease mapping.txt, without keep rules.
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
        assertTrue("Tracing must be active in the release target", Trace.isEnabled())

        val deadline = System.currentTimeMillis() + 5_000
        var lines = appendedLines(logFile, offset, session)
        while (lines.size < 4 && System.currentTimeMillis() < deadline) {
            Thread.sleep(100)
            lines = appendedLines(logFile, offset, session)
        }
        assertEquals("Mapping, resume, suspend and terminal reach release private writer", 4, lines.size)
        val expected = listOf("event=lookup_mapping", "event=coroutine_resume", "event=coroutine_suspend", "event=lookup_terminal")
        val positions = expected.map { token -> lines.indexOfFirst { token in it } }
        assertTrue(positions.all { it >= 0 } && positions.zipWithNext().all { (a, b) -> a < b })
        assertTrue(lines.any { "outcome=returned" in it && "complete=true" in it })
        assertFalse(lines.any { "password=" in it || "seed=" in it || "SEC065_SECRET_" in it })
        context.filesDir.resolve(OUTPUT_FILE).writeText((lines + "Trace.isEnabled=${Trace.isEnabled()}").joinToString(System.lineSeparator()))
        val reportText = (lines + "Trace.isEnabled=${Trace.isEnabled()}").joinToString(System.lineSeparator())
        instrumentation.sendStatus(0, Bundle().apply { putString("stream", "SEC065_RELEASE_PRIVATE_OUTPUT_BEGIN" + System.lineSeparator() + reportText + System.lineSeparator() + "SEC065_RELEASE_PRIVATE_OUTPUT_END") })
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

    private companion object {
        const val OUTPUT_FILE = "sec065-r8-lookup-trace-release.txt"
    }
}
