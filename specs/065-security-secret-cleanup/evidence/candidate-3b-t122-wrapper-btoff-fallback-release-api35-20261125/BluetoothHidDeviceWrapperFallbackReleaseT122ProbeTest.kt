package com.chimali.security

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothManager
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperFallbackReleaseT122ProbeTest {
    @Test
    fun bluetoothOffTimeoutFallbackOmitsSyntheticFilesystemDetails() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val targetContext = instrumentation.targetContext
        val adapter = targetContext.getSystemService(BluetoothManager::class.java)?.adapter
        assumeTrue("run only while this device's Bluetooth adapter is off", adapter?.state == BluetoothAdapter.STATE_OFF)

        val appFilesDir = targetContext.filesDir
        val logsPath = File(appFilesDir, "logs")
        val backupPath = File(appFilesDir, "t122-wrapper-logs-backup-${Process.myPid()}")
        val marker = "T122_WRAPPER_FALLBACK_SENTINEL_20261125"
        val originalErr = System.err
        val capturedErr = ByteArrayOutputStream()
        val capturedStream = PrintStream(capturedErr, true, Charsets.UTF_8.name())
        val hadExistingLogs = logsPath.exists()
        try {
            assertFalse("isolated backup path is unused", backupPath.exists())
            if (hadExistingLogs) assertTrue("preserve diagnostic app logs", logsPath.renameTo(backupPath))
            assertTrue("regular file blocks the app logs directory", logsPath.createNewFile())
            logsPath.writeText(marker)

            System.setErr(capturedStream)
            val wrapper = BluetoothHidDeviceWrapper(targetContext)
            val result = runCatching { wrapper.initialize() }
            assertTrue("Bluetooth-off initialization fails", result.isFailure || result.getOrNull()?.isFailure == true)

            val fallback = capturedErr.toString(Charsets.UTF_8.name())
            assertTrue("configured writer emits fixed unavailable fallback", fallback.contains("CrashReportingWriter: local log unavailable"))
            assertFalse("fallback omits synthetic message marker", fallback.contains(marker))
            assertFalse("fallback omits app files path", fallback.contains(appFilesDir.absolutePath))
            assertFalse("fallback omits filesystem exception detail", fallback.contains("not a directory"))

            val descriptor =
                instrumentation.uiAutomation.executeShellCommand(
                    "logcat -d --pid=${Process.myPid()} -v brief",
                )
            val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
            assertFalse("release Logcat omits fixed timeout diagnostic", logcat.contains("initialize() timed out after"))
            assertFalse("release Logcat omits synthetic fallback marker", logcat.contains(marker))
        } finally {
            System.setErr(originalErr)
            capturedStream.close()
            if (logsPath.isFile) logsPath.delete()
            if (backupPath.exists()) assertTrue("restore diagnostic app logs", backupPath.renameTo(logsPath))
        }
    }
}
