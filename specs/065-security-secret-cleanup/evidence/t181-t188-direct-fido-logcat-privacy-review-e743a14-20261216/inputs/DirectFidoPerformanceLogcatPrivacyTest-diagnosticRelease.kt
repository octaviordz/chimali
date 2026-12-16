package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.isDebug
import com.chimali.fido2.util.performance.BaselineMeasurements
import com.chimali.fido2.util.performance.LatencyOperation
import java.util.Base64
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Verifies BaselineMeasurements suppresses its direct Android Log sink in diagnosticRelease. */
@RunWith(AndroidJUnit4::class)
class DirectFidoPerformanceLogcatPrivacyTest {
    @Test
    fun diagnosticReleaseSuppressesDirectPerformanceLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val targetDebuggable = context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0
        assertFalse("diagnosticRelease target must not be debuggable", targetDebuggable)
        assertFalse("diagnosticRelease isDebug branch must be false", isDebug)
        val runId = "SEC065_RUN_DIRECT_SINK_${System.currentTimeMillis()}"
        val marker = "SEC065_PACKET_MARKER_${System.currentTimeMillis()}"
        val packet = marker.encodeToByteArray()
        val encodedMarker = Base64.getEncoder().encodeToString(packet)
        val hexMarker = packet.joinToString("") { byte -> "%02x".format(byte) }
        val begin = "$runId-BEGIN"
        val end = "$runId-END"
        val disconnectBegin = "$runId-DISCONNECT-BEGIN"
        val disconnectEnd = "$runId-DISCONNECT-END"

        try {
            Log.i(TEST_TAG, begin)
            BaselineMeasurements.start(LatencyOperation.MAKE_CREDENTIAL)
            BaselineMeasurements.processingComplete(LatencyOperation.MAKE_CREDENTIAL)
            BaselineMeasurements.trackResponse(LatencyOperation.MAKE_CREDENTIAL, listOf(packet))
            BaselineMeasurements.reportAccepted(packet, accepted = true)
            Log.i(TEST_TAG, end)

            val logOutput = instrumentation.readLogcatForProcess(Process.myPid())
            val beginIndex = logOutput.lastIndexOf(begin)
            val endIndex = logOutput.indexOf(end, beginIndex + begin.length)
            assertTrue("Direct-sink capture must contain its start marker", beginIndex >= 0)
            assertTrue("Direct-sink capture must contain its end marker", endIndex > beginIndex)
            val emittedSegment = logOutput.substring(beginIndex + begin.length, endIndex)
            assertFalse(
                "diagnosticRelease must suppress the direct MakeCredential Logcat record",
                emittedSegment.contains("operation=MakeCredential"),
            )
            assertFalse("diagnosticRelease must suppress direct timing fields", emittedSegment.contains("total_ns="))
            assertFalse("Raw synthetic packet text must not reach Logcat", emittedSegment.contains(marker))
            assertFalse("Base64 synthetic packet text must not reach Logcat", emittedSegment.contains(encodedMarker))
            assertFalse("Hex synthetic packet text must not reach Logcat", emittedSegment.contains(hexMarker))

            Log.i(TEST_TAG, disconnectBegin)
            BaselineMeasurements.start(LatencyOperation.GET_ASSERTION)
            BaselineMeasurements.disconnect()
            Log.i(TEST_TAG, disconnectEnd)
            val disconnectOutput = instrumentation.readLogcatForProcess(Process.myPid())
            val disconnectStartIndex = disconnectOutput.lastIndexOf(disconnectBegin)
            val disconnectEndIndex =
                disconnectOutput.indexOf(
                    disconnectEnd,
                    disconnectStartIndex + disconnectBegin.length,
                )
            assertTrue("Disconnect capture must contain its start marker", disconnectStartIndex >= 0)
            assertTrue("Disconnect capture must contain its end marker", disconnectEndIndex > disconnectStartIndex)
            val disconnectSegment =
                disconnectOutput.substring(
                    disconnectStartIndex + disconnectBegin.length,
                    disconnectEndIndex,
                )
            assertFalse(
                "diagnosticRelease must suppress the direct incomplete-disconnect Logcat record",
                disconnectSegment.contains("incomplete=true reason=disconnect"),
            )
            assertFalse(
                "Disconnect diagnostics must omit the synthetic packet text",
                disconnectSegment.contains(marker),
            )
            assertFalse(
                "Disconnect diagnostics must omit the Base64 packet text",
                disconnectSegment.contains(encodedMarker),
            )
            assertFalse("Disconnect diagnostics must omit the hex packet text", disconnectSegment.contains(hexMarker))
        } finally {
            BaselineMeasurements.disconnect()
            packet.fill(0)
        }
    }

    private fun android.app.Instrumentation.readLogcatForProcess(pid: Int): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 500 --pid $pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val TEST_TAG = "SEC065-Direct-Sink"
    }
}
