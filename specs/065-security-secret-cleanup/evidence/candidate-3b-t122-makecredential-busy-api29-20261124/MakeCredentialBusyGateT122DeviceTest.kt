package com.chimali.fido2.ctap2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.domain.service.CeremonyLock
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class MakeCredentialBusyGateT122DeviceTest {
    @Test
    fun busyGateEmitsFixedDiagnosticAndKeepsOtherOwnerLock() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertEquals("com.chimali.t122mcapi29", context.packageName)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val lock = CeremonyLock()
        assertTrue("Synthetic prior ceremony acquired the shared lock", lock.tryLock())
        val handler = Ctap2MakeCredentialHandler(CborCodec(), HidReportParser(), Fido2UiEventBus(), lock)
        val marker = "SEC065_T122_MC_BUSY_REQUEST_20261124"
        val payload = byteArrayOf(0x01) + marker.encodeToByteArray()
        val runId = "SEC065_T122_MC_BUSY_${System.currentTimeMillis()}"
        val begin = "$runId-BEGIN"
        val end = "$runId-END"
        val logFile = File(File(context.filesDir, "logs"), "fido2_crash_log.txt")
        try {
            Log.i(TEST_TAG, begin)
            val result = handler.handleRaw(payload)
            assertEquals("CHANNEL_BUSY status", 0x06, result.status.toInt() and 0xFF)
            assertTrue("Rejected ceremony did not release the existing owner's lock", lock.isLocked)

            val privateOutput = logFile.readText()
            assertTrue(privateOutput.contains("Authenticator is busy with another ceremony"))
            assertFalse(privateOutput.contains(marker))
            val privateEntry = privateOutput.lineSequence().single { it.contains("Authenticator is busy") }
            Log.i(TEST_TAG, "PRIVATE_FILE_ENTRY:$privateEntry")
            Log.i(TEST_TAG, end)

            val pid = Process.myPid()
            val logcat = instrumentation.readShellOutput("logcat -d -t 1400 --pid $pid -v raw")
            val beginIndex = logcat.lastIndexOf(begin)
            val endIndex = logcat.indexOf(end, beginIndex + begin.length)
            assertTrue("Process Logcat contains the begin marker", beginIndex >= 0)
            assertTrue("Process Logcat contains the end marker", endIndex > beginIndex)
            val emitted = logcat.substring(beginIndex + begin.length, endIndex)
            assertTrue(emitted.contains("Authenticator is busy with another ceremony"))
            assertFalse(emitted.contains(marker))
        } finally {
            payload.fill(0)
            lock.unlock()
        }
        Unit
    }

    private fun android.app.Instrumentation.readShellOutput(command: String): String {
        val descriptor: ParcelFileDescriptor = uiAutomation.executeShellCommand(command)
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val TEST_TAG = "SEC065-T122-MakeCredential"
    }
}
