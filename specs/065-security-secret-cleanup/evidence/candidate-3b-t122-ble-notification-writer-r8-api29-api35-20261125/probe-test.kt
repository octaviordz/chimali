package com.chimali.security

import android.app.Instrumentation
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.data.transport.BleNotificationWriter
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.Job
import kotlinx.coroutines.SupervisorJob
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Tests one candidate emitter in non-debuggable diagnosticRelease with a temporary R8 keep seam. */
@RunWith(AndroidJUnit4::class)
class BleNotificationWriterDiagnosticReleaseT122Test {
    @Test
    fun queueOverflowUsesBoundedDiagnosticInReleaseDestinations() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val initialLength = if (logFile.exists()) logFile.length() else 0L
        val marker = "SEC065_T122_BLE_RELEASE_MARKER_${System.currentTimeMillis()}"
        val packet = marker.encodeToByteArray()
        val markerHex = packet.joinToString("") { byte -> "%02x".format(byte) }
        val markerBase64 = java.util.Base64.getEncoder().encodeToString(packet)
        val begin = "$marker-BEGIN"
        val end = "$marker-END"
        val scope = CoroutineScope(SupervisorJob() + Dispatchers.Unconfined)

        try {
            Log.i(TEST_TAG, begin)
            val writer =
                BleNotificationWriter(
                    scope = scope,
                    maxMsgSize = 1,
                    sendGattNotification = { _, _ -> true },
                    isSessionCurrent = { true },
                    onSessionStalled = {},
                )
            val accepted = writer.enqueue(ByteArray(1027) { packet[it % packet.size] }, isKeepalive = false, sessionGeneration = 65L)
            Log.i(TEST_TAG, end)

            assertFalse("Oversized synthetic packet must be rejected", accepted)
            assertFalse(
                "Target must be non-debuggable diagnosticRelease",
                context.applicationInfo.flags and android.content.pm.ApplicationInfo.FLAG_DEBUGGABLE != 0,
            )

            val logcat = instrumentation.readProcessLogcat(Process.myPid())
            val beginIndex = logcat.lastIndexOf(begin)
            val endIndex = logcat.indexOf(end, beginIndex + begin.length)
            assertTrue("Target-process Logcat start marker missing", beginIndex >= 0)
            assertTrue("Target-process Logcat end marker missing", endIndex > beginIndex)
            val segment = logcat.substring(beginIndex + begin.length, endIndex)
            assertFalse("Release target unexpectedly routes the warning to Logcat", segment.contains(MESSAGE))
            assertFalse("Raw marker reached Logcat", segment.contains(marker))
            assertFalse("Base64 marker reached Logcat", segment.contains(markerBase64))
            assertFalse("Hex marker reached Logcat", segment.contains(markerHex))

            val privateOutput = waitForAppendedLog(logFile, initialLength)
            assertTrue("Fixed warning did not reach configured private writer", privateOutput.contains(MESSAGE))
            assertFalse("Raw marker reached private output", privateOutput.contains(marker))
            assertFalse("Base64 marker reached private output", privateOutput.contains(markerBase64))
            assertFalse("Hex marker reached private output", privateOutput.contains(markerHex))
            Log.i(
                TEST_TAG,
                "ASSERTIONS privateWarningPresent=true releaseLogcatWarningPresent=false packetMarkersPresent=false debuggable=false",
            )
        } finally {
            scope.coroutineContext[Job]?.cancel()
            packet.fill(0)
        }
    }

    private fun Instrumentation.readProcessLogcat(pid: Int): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 1000 --pid=$pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun waitForAppendedLog(file: java.io.File, initialLength: Long): String {
        val deadline = System.currentTimeMillis() + 5000L
        while (System.currentTimeMillis() < deadline) {
            if (file.exists() && file.length() > initialLength) {
                return java.io.RandomAccessFile(file, "r").use { input ->
                    val offset = if (input.length() < initialLength) 0L else initialLength
                    input.seek(offset)
                    ByteArray((input.length() - offset).toInt()).also(input::readFully).decodeToString()
                }
            }
            Thread.sleep(25L)
        }
        return ""
    }

    private companion object {
        const val TEST_TAG = "SEC065-T122-BLE-R8"
        const val MESSAGE = "BleNotificationWriter: Queue capacity exceeded"
    }
}
