package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import com.chimali.fido2.util.logging.AndroidLogDirectoryProvider
import com.chimali.fido2.util.logging.LocalCrashReportingLogWriter
import com.chimali.fido2.util.logging.PrivacyScrubbingLogWriter
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothAdapterStateWaiterConfiguredOutputT122ProbeTest {
    @Test
    fun turningOnRetryDiagnosticsUseConfiguredDebugDestinations() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val adapter = mockk<BluetoothAdapter>()
        every { adapter.state } returnsMany
            listOf(
                BluetoothAdapter.STATE_TURNING_ON,
                BluetoothAdapter.STATE_TURNING_ON,
                BluetoothAdapter.STATE_ON,
            )

        val currentLog = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startingLength = if (currentLog.exists()) currentLog.length() else 0L
        val pid = Process.myPid().toString()
        val expectedMessages =
            listOf(
                "Bluetooth is turning on, waiting 500ms (attempt 1)...",
                "Bluetooth is turning on, waiting 500ms (attempt 2)...",
            )
        val beforeLogcat = readProcessLogcat(instrumentation)
        val beforeCounts = expectedMessages.associateWith { message -> countMessage(beforeLogcat, pid, message) }
        val previousWriters = Logger.mutableConfig.logWriterList
        try {
            Logger.setLogWriters(
                listOf(
                    PrivacyScrubbingLogWriter(LogcatWriter()),
                    LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(context)),
                ),
            )

            val result = BluetoothAdapterStateWaiter { adapter }.waitForBluetoothToTurnOn()

            assertEquals(BluetoothAdapter.STATE_ON, result)
            verify(exactly = 3) { adapter.state }
            val afterLogcat = readProcessLogcat(instrumentation)
            expectedMessages.forEach { message ->
                assertEquals(
                    "Configured scrubbed Logcat receives exactly one fixed retry message",
                    beforeCounts.getValue(message) + 1,
                    countMessage(afterLogcat, pid, message),
                )
            }
            assertFalse(
                "DEBUG retry messages are not appended to the INFO-and-higher private writer",
                readAppended(currentLog, startingLength).contains("Bluetooth is turning on"),
            )
        } finally {
            Logger.setLogWriters(previousWriters)
        }
    }

    private fun readProcessLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor =
            instrumentation.uiAutomation.executeShellCommand(
                "logcat -d -t 3000 --pid ${Process.myPid()} -v threadtime",
            )
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun countMessage(
        logcat: String,
        pid: String,
        message: String,
    ): Int =
        logcat.lineSequence().count { line -> line.contains(pid) && line.contains(message) }

    private fun readAppended(
        file: File,
        startingLength: Long,
    ): String {
        if (!file.exists() || file.length() <= startingLength) return ""
        return file.inputStream().bufferedReader().use { reader ->
            reader.skip(startingLength)
            reader.readText()
        }
    }
}
