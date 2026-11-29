package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.util.performance.BaselineMeasurements
import com.chimali.fido2.util.performance.LatencyOperation
import java.util.Base64
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises over-budget and inconsistent timing classifications at the direct Android Log sink. */
@RunWith(AndroidJUnit4::class)
class DirectFidoPerformanceTimingBranchesPrivacyProbeTest {
    @Test
    fun timingClassificationsEmitOnlyFixedFieldsAndSyntheticMarkerStaysAbsent() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val runId = "SEC065_RUN_TIMING_BRANCHES_${System.currentTimeMillis()}"
        val overBudgetMarker = "SEC065_OVER_BUDGET_PACKET_${System.currentTimeMillis()}"
        val overBudgetPacket = overBudgetMarker.encodeToByteArray()
        val inconsistentMarker = "SEC065_INCONSISTENT_PACKET_${System.currentTimeMillis()}"
        val inconsistentPacket = inconsistentMarker.encodeToByteArray()

        try {
            val overBudgetBegin = "$runId-OVER-BUDGET-BEGIN"
            val overBudgetEnd = "$runId-OVER-BUDGET-END"
            Log.i(TEST_TAG, overBudgetBegin)
            BaselineMeasurements.start(LatencyOperation.MAKE_CREDENTIAL)
            Thread.sleep(240L)
            BaselineMeasurements.processingComplete(LatencyOperation.MAKE_CREDENTIAL)
            BaselineMeasurements.trackResponse(LatencyOperation.MAKE_CREDENTIAL, listOf(overBudgetPacket))
            BaselineMeasurements.reportAccepted(overBudgetPacket, accepted = true)
            Log.i(TEST_TAG, overBudgetEnd)
            val overBudgetSegment = extractSegment(instrumentation.readLogcatForProcess(Process.myPid()), overBudgetBegin, overBudgetEnd)
            assertTrue("The fixed operation label must reach Logcat", overBudgetSegment.contains("operation=MakeCredential"))
            assertTrue("The over-budget classification must be explicit", overBudgetSegment.contains("internal_budget=OVER_BUDGET"))
            assertTrue("The accepted send outcome must be explicit", overBudgetSegment.contains("reports_accepted=true"))
            assertFalse("Raw over-budget packet text must not reach Logcat", overBudgetSegment.contains(overBudgetMarker))
            assertFalse("Base64 over-budget packet text must not reach Logcat", overBudgetSegment.contains(Base64.getEncoder().encodeToString(overBudgetPacket)))
            assertFalse("Hex over-budget packet text must not reach Logcat", overBudgetSegment.contains(overBudgetPacket.joinToString("") { "%02x".format(it) }))

            val inconsistentBegin = "$runId-INCONSISTENT-BEGIN"
            val inconsistentEnd = "$runId-INCONSISTENT-END"
            Log.i(TEST_TAG, inconsistentBegin)
            BaselineMeasurements.start(LatencyOperation.GET_ASSERTION)
            BaselineMeasurements.startUserInteraction(LatencyOperation.GET_ASSERTION)
            BaselineMeasurements.processingComplete(LatencyOperation.GET_ASSERTION)
            Thread.sleep(25L)
            BaselineMeasurements.endUserInteraction(LatencyOperation.GET_ASSERTION)
            BaselineMeasurements.trackResponse(LatencyOperation.GET_ASSERTION, listOf(inconsistentPacket))
            BaselineMeasurements.reportAccepted(inconsistentPacket, accepted = true)
            Log.i(TEST_TAG, inconsistentEnd)
            val inconsistentSegment = extractSegment(instrumentation.readLogcatForProcess(Process.myPid()), inconsistentBegin, inconsistentEnd)
            assertTrue("The fixed operation label must reach Logcat", inconsistentSegment.contains("operation=GetAssertion"))
            assertTrue("Inconsistent internal timing must be unavailable", inconsistentSegment.contains("internal_ns=unavailable"))
            assertTrue("Inconsistent timing must not claim a budget result", inconsistentSegment.contains("internal_budget=NOT_EVALUATED"))
            assertTrue("Completed user interaction must be closed", inconsistentSegment.contains("user_window_open=false"))
            assertFalse("Raw inconsistent packet text must not reach Logcat", inconsistentSegment.contains(inconsistentMarker))
            assertFalse("Base64 inconsistent packet text must not reach Logcat", inconsistentSegment.contains(Base64.getEncoder().encodeToString(inconsistentPacket)))
            assertFalse("Hex inconsistent packet text must not reach Logcat", inconsistentSegment.contains(inconsistentPacket.joinToString("") { "%02x".format(it) }))
        } finally {
            BaselineMeasurements.disconnect()
            overBudgetPacket.fill(0)
            inconsistentPacket.fill(0)
        }
    }

    private fun extractSegment(
        logOutput: String,
        begin: String,
        end: String,
    ): String {
        val beginIndex = logOutput.lastIndexOf(begin)
        val endIndex = logOutput.indexOf(end, beginIndex + begin.length)
        assertTrue("Direct-sink capture must contain its start marker", beginIndex >= 0)
        assertTrue("Direct-sink capture must contain its end marker", endIndex > beginIndex)
        return logOutput.substring(beginIndex + begin.length, endIndex)
    }

    private fun android.app.Instrumentation.readLogcatForProcess(pid: Int): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 500 --pid $pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val TEST_TAG = "SEC065-Direct-Timing-Branches"
    }
}
