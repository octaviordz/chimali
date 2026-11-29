package com.chimali.security

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.lang.reflect.Modifier
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises the minified production API using only the generated R8 mapping names. */
@RunWith(AndroidJUnit4::class)
class LatencyProfilerMappedDiagnosticReleaseProbeTest {
    @Test
    fun mappedUnmatchedEndWritesFixedWarningToConfiguredPrivateFile() {
        val args = InstrumentationRegistry.getArguments()
        val profilerName = requireNotNull(args.getString("profilerClass"))
        val operationName = requireNotNull(args.getString("operationClass"))
        val assertionField = requireNotNull(args.getString("getAssertionField"))
        val profilerClass = Class.forName(profilerName)
        val operationClass = Class.forName(operationName)
        val operation = operationClass.getField(assertionField).get(null)
        val method =
            profilerClass.declaredMethods.single {
                it.parameterTypes.contentEquals(arrayOf(operationClass, java.lang.Boolean.TYPE))
            }.apply { isAccessible = true }
        val receiver =
            if (Modifier.isStatic(method.modifiers)) {
                null
            } else {
                profilerClass.declaredFields
                    .single { Modifier.isStatic(it.modifiers) && it.type == profilerClass }
                    .apply { isAccessible = true }
                    .get(null)
            }

        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val file = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val before = file.readTextOrEmpty()
        val beforeCount = before.lineSequence().count { MESSAGE in it }

        val result = method.invoke(receiver, operation, false)
        assertTrue("R8 may erase the unused return value, otherwise unmatched end returns -1", result == null || result == -1L)

        val deadline = System.currentTimeMillis() + 5_000
        var appended = ""
        while (!appended.contains(MESSAGE) && System.currentTimeMillis() < deadline) {
            Thread.sleep(100)
            appended = file.readTextOrEmpty().removePrefix(before)
        }
        val afterCount = file.readTextOrEmpty().lineSequence().count { MESSAGE in it }
        assertTrue("Configured private writer must receive the fixed warning", appended.contains(MESSAGE))
        assertTrue("One new warning should be appended", beforeCount + 1 == afterCount)
        assertTrue("No synthetic payload marker should be emitted", !appended.contains("SEC065_"))
    }

    private fun File.readTextOrEmpty(): String = if (exists()) readText() else ""

    private companion object {
        const val MESSAGE = "LatencyProfiler.end called without matching start"
    }
}
