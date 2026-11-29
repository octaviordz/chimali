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
class BluetoothHidDeviceWrapperBluetoothOffReleaseT122ProbeTest {
    @Test
    fun initializeWithBluetoothOffEmitsFixedReleaseDiagnosticToPrivateFileOnly() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertFalse("diagnostic target is non-debuggable", context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
        val adapter = context.getSystemService(BluetoothManager::class.java)?.adapter
        assumeTrue("run only while this device's Bluetooth adapter is off", adapter?.state == BluetoothAdapter.STATE_OFF)

        val privateLog = File(context.filesDir, "logs/fido2_crash_log.txt")
        val offset = if (privateLog.exists()) privateLog.length() else 0L
        val logcatBefore = readLogcatForProcess(Process.myPid())
        val wrapper = BluetoothHidDeviceWrapper(context)
        val result = runCatching { wrapper.initialize() }
        assertTrue("Bluetooth-off initialization fails", result.isFailure || result.getOrNull()?.isFailure == true)

        val appended = privateLog.readFrom(offset)
        val fixedDiagnostic = "initialize() timed out after 5s - onServiceConnected never received."
        assertTrue("fixed initialization diagnostic reaches private output", appended.contains(fixedDiagnostic))
        val logcatAfter = readLogcatForProcess(Process.myPid())
        assertFalse("release Logcat omits fixed initialization diagnostic", logcatAfter.contains(fixedDiagnostic))
    }

    private fun readLogcatForProcess(pid: Int): String {
        val descriptor =
            InstrumentationRegistry.getInstrumentation().uiAutomation
                .executeShellCommand("logcat -d -t 500 --pid $pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return inputStream().bufferedReader().use { reader ->
            if (offset > 0L) reader.skip(offset)
            reader.readText()
        }
    }
}
