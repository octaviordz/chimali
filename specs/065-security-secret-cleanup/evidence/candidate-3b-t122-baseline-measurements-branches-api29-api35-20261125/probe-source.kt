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

/** Exercises direct performance-log branches that were not covered by the initial sink probe. */
@RunWith(AndroidJUnit4::class)
class DirectFidoPerformanceLogcatBranchesPrivacyProbeTest {
    @Test
    fun rejectedResponseAndOpenUserWindowEmitOnlyFixedOutcomeFields() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val runId = "SEC065_RUN_DIRECT_BRANCHES_${System.currentTimeMillis()}"
        val rejectedMarker = "SEC065_REJECTED_PACKET_${System.currentTimeMillis()}"
        val rejectedPacket = rejectedMarker.encodeToByteArray()
        val openWindowMarker = "SEC065_OPEN_WINDOW_PACKET_${System.currentTimeMillis()}"
        val openWindowPacket = openWindowMarker.encodeToByteArray()

        try {
            val rejectedBegin = "$runId-REJECTED-BEGIN"
            val rejectedEnd = "$runId-REJECTED-END"
            Log.i(TEST_TAG, rejectedBegin)
            BaselineMeasurements.start(LatencyOperation.MAKE_CREDENTIAL)
            BaselineMeasurements.processingComplete(LatencyOperation.MAKE_CREDENTIAL)
            BaselineMeasurements.trackResponse(LatencyOperation.MAKE_CREDENTIAL, listOf(rejectedPacket))
            BaselineMeasurements.reportAccepted(rejectedPacket, accepted = false)
            Log.i(TEST_TAG, rejectedEnd)
            val rejectedSegment = extractSegment(instrumentation.readLogcatForProcess(Process.myPid()), rejectedBegin, rejectedEnd)
            assertTrue("The fixed MakeCredential label must reach Logcat", rejectedSegment.contains("operation=MakeCredential"))
            assertTrue("The rejected send outcome must be explicit", rejectedSegment.contains("reports_accepted=false"))
            assertTrue("A rejected send must not claim a budget result", rejectedSegment.contains("internal_budget=NOT_EVALUATED"))
            assertFalse("Raw rejected packet text must not reach Logcat", rejectedSegment.contains(rejectedMarker))
            assertFalse("Base64 rejected packet text must not reach Logcat", rejectedSegment.contains(Base64.getEncoder().encodeToString(rejectedPacket)))
            assertFalse("Hex rejected packet text must not reach Logcat", rejectedSegment.contains(rejectedPacket.joinToString("") { "%02x".format(it) }))

            val openWindowBegin = "$runId-OPEN-WINDOW-BEGIN"
            val openWindowEnd = "$runId-OPEN-WINDOW-END"
            Log.i(TEST_TAG, openWindowBegin)
            BaselineMeasurements.start(LatencyOperation.GET_ASSERTION)
            BaselineMeasurements.startUserInteraction(LatencyOperation.GET_ASSERTION)
            BaselineMeasurements.processingComplete(LatencyOperation.GET_ASSERTION)
            BaselineMeasurements.trackResponse(LatencyOperation.GET_ASSERTION, listOf(openWindowPacket))
            BaselineMeasurements.reportAccepted(openWindowPacket, accepted = true)
            Log.i(TEST_TAG, openWindowEnd)
            val openWindowSegment = extractSegment(instrumentation.readLogcatForProcess(Process.myPid()), openWindowBegin, openWindowEnd)
            assertTrue("The fixed GetAssertion label must reach Logcat", openWindowSegment.contains("operation=GetAssertion"))
            assertTrue("An open user window must be explicit", openWindowSegment.contains("user_window_open=true"))
            assertTrue("Unavailable internal timing must be explicit", openWindowSegment.contains("internal_ns=unavailable"))
            assertTrue("An open user window must not claim a budget result", openWindowSegment.contains("internal_budget=NOT_EVALUATED"))
            assertFalse("Raw open-window packet text must not reach Logcat", openWindowSegment.contains(openWindowMarker))
            assertFalse("Base64 open-window packet text must not reach Logcat", openWindowSegment.contains(Base64.getEncoder().encodeToString(openWindowPacket)))
            assertFalse("Hex open-window packet text must not reach Logcat", openWindowSegment.contains(openWindowPacket.joinToString("") { "%02x".format(it) }))
        } finally {
            BaselineMeasurements.disconnect()
            rejectedPacket.fill(0)
            openWindowPacket.fill(0)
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
        const val TEST_TAG = "SEC065-Direct-Sink-Branches"
    }
}
