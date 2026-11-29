package com.chimali.security

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothManager
import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperRotationReleaseT122ProbeTest {
    @Test
    fun bluetoothOffTimeoutRotatesPrivateLogAndWritesFixedEventToCurrentFile() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertFalse("diagnostic target is non-debuggable", context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
        val adapter = context.getSystemService(BluetoothManager::class.java)?.adapter
        assumeTrue("run only while this device's Bluetooth adapter is off", adapter?.state == BluetoothAdapter.STATE_OFF)

        val logDirectory = File(context.filesDir, "logs")
        assertTrue("app log directory is initialized", logDirectory.isDirectory)
        val currentLog = File(logDirectory, "fido2_crash_log.txt")
        val rotatedLog = File(logDirectory, "fido2_crash_log.bak")
        val marker = "T122_SYNTHETIC_ROTATION_SENTINEL_20261125"
        currentLog.writeText(marker + "\n" + "x".repeat(5 * 1024 * 1024))
        rotatedLog.delete()

        val logcatBefore = readLogcatForProcess(Process.myPid())
        val wrapper = BluetoothHidDeviceWrapper(context)
        val result = runCatching { wrapper.initialize() }
        assertTrue("Bluetooth-off initialization fails", result.isFailure || result.getOrNull()?.isFailure == true)

        assertTrue("writer rotates oversized current log", rotatedLog.exists())
        val backupText = rotatedLog.readText()
        val currentText = currentLog.readText()
        val fixedDiagnostic = "initialize() timed out after 5s - onServiceConnected never received."
        assertTrue("synthetic preexisting content is in the rotated backup", backupText.contains(marker))
        assertTrue("fixed timeout diagnostic reaches the new current log", currentText.contains(fixedDiagnostic))
        assertFalse("rotated current log does not retain synthetic prior content", currentText.contains(marker))
        val logcatAfter = readLogcatForProcess(Process.myPid())
        assertFalse("release Logcat omits fixed timeout diagnostic", logcatAfter.contains(fixedDiagnostic))
        assertFalse("release Logcat omits synthetic rotation sentinel", logcatAfter.contains(marker))
    }

    private fun readLogcatForProcess(pid: Int): String {
        val descriptor =
            InstrumentationRegistry.getInstrumentation().uiAutomation
                .executeShellCommand("logcat -d -t 500 --pid $pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
