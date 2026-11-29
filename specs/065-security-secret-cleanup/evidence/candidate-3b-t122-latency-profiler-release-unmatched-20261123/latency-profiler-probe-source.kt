package com.chimali.security

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.util.performance.LatencyOperation
import com.chimali.fido2.util.performance.LatencyProfiler
import java.io.File
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Temporary candidate-bound probe for the release-derived configured diagnostic writer. */
@RunWith(AndroidJUnit4::class)
class LatencyProfilerDiagnosticReleaseProbeTest {
    @Test
    fun unmatchedEndWritesOnlyTheFixedDiagnosticToTheConfiguredPrivateFile() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        val file = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val before = file.readTextOrEmpty()
        val beforeCount = before.lineSequence().count { MESSAGE in it }

        assertTrue(LatencyProfiler.end(LatencyOperation.GET_ASSERTION, responseAccepted = false) == -1L)

        val deadline = System.currentTimeMillis() + 5_000
        var appended = ""
        while (!appended.contains(MESSAGE) && System.currentTimeMillis() < deadline) {
            Thread.sleep(100)
            val current = file.readTextOrEmpty()
            appended = current.removePrefix(before)
        }
        val afterCount = file.readTextOrEmpty().lineSequence().count { MESSAGE in it }
        assertTrue("Configured private writer must receive one fixed unmatched-start warning", appended.contains(MESSAGE))
        assertTrue("Exactly one new warning should be appended", afterCount == beforeCount + 1)
        assertTrue("No raw/synthetic payload should be present", !appended.contains("SEC065_"))
    }

    private fun File.readTextOrEmpty(): String = if (exists()) readText() else ""

    private companion object {
        const val MESSAGE = "LatencyProfiler.end called without matching start"
    }
}
