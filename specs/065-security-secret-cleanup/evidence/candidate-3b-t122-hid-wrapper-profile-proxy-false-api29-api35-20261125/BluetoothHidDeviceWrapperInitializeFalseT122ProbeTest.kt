package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothProfile
import android.content.Context
import android.content.ContextWrapper
import android.os.ParcelFileDescriptor
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import com.chimali.fido2.domain.exception.Fido2Exception
import com.chimali.fido2.util.logging.AndroidLogDirectoryProvider
import com.chimali.fido2.util.logging.LocalCrashReportingLogWriter
import com.chimali.fido2.util.logging.PrivacyScrubbingLogWriter
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperInitializeFalseT122ProbeTest {
    @Test
    fun profileProxyFalseEmitsFixedDestinationsThenPropagatesOnFirstAttempt() = runBlocking {
        val adapter = mockk<BluetoothAdapter>()
        every { adapter.state } returns BluetoothAdapter.STATE_ON
        every {
            adapter.getProfileProxy(any(), any(), BluetoothProfile.HID_DEVICE)
        } returns false
        val manager = mockk<BluetoothManager>()
        every { manager.adapter } returns adapter
        val baseContext = InstrumentationRegistry.getInstrumentation().targetContext
        val isolatedFilesDir = File(baseContext.cacheDir, "t122-hid-proxy-false-${System.nanoTime()}")
        assertTrue(isolatedFilesDir.mkdirs())
        val context = object : ContextWrapper(baseContext) {
            override fun getSystemService(name: String): Any? =
                if (name == Context.BLUETOOTH_SERVICE) manager else super.getSystemService(name)

            override fun getFilesDir(): File = isolatedFilesDir
        }
        val logFile = File(isolatedFilesDir, "logs/fido2_crash_log.txt")
        val expectedMessage = "getProfileProxy returned false - Bluetooth may be off or profile unsupported"
        val pid = android.os.Process.myPid()
        val previousWriters = Logger.mutableConfig.logWriterList
        val wrapper = BluetoothHidDeviceWrapper(context)
        try {
            Logger.setLogWriters(
                listOf(
                    PrivacyScrubbingLogWriter(LogcatWriter()),
                    LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(context)),
                ),
            )
            val logcatBefore = readLogcatForProcess(pid)

            val thrown = runCatching { wrapper.initialize() }.exceptionOrNull()

            assertTrue(thrown is Fido2Exception.BluetoothException)
            assertEquals("Failed to request HID proxy. Is Bluetooth on?", thrown?.message)
            verify(exactly = 1) {
                adapter.getProfileProxy(any(), any(), BluetoothProfile.HID_DEVICE)
            }
            assertTrue(logFile.exists())
            assertTrue(logFile.readText().contains(expectedMessage))
            val logcatAfter = readLogcatForProcess(pid)
            assertEquals(
                occurrences(logcatBefore, expectedMessage) + 1,
                occurrences(logcatAfter, expectedMessage),
            )
        } finally {
            wrapper.close()
            Logger.setLogWriters(previousWriters)
            isolatedFilesDir.deleteRecursively()
        }
    }

    private fun readLogcatForProcess(pid: Int): String {
        val descriptor =
            InstrumentationRegistry.getInstrumentation().uiAutomation
                .executeShellCommand("logcat -d -t 500 --pid $pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun occurrences(text: String, marker: String): Int =
        Regex(Regex.escape(marker)).findAll(text).count()
}
