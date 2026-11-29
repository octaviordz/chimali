package com.chimali.security

import android.bluetooth.BluetoothAdapter
import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.io.RandomAccessFile
import kotlin.coroutines.Continuation
import kotlin.coroutines.intrinsics.COROUTINE_SUSPENDED
import kotlin.coroutines.resume
import kotlin.coroutines.suspendCoroutine
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothAdapterWaiterReleaseDestinationT122ProbeTest {
    @Test
    fun permissionFailureUsesConfiguredReleaseDestinationWithoutExceptionDetail() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val pid = Process.myPid().toString()
        val expected = "registerApp: Failed to query Bluetooth state (permission denied)"
        val runId = SystemClock.elapsedRealtime()
        val marker = "SEC065_T122_ADAPTER_PERMISSION_${runId}_EXCEPTION_DETAIL"
        val before = countTargetMessage(readLogcat(instrumentation), pid, expected)

        val waiterClass = Class.forName("com.chimali.fido2.bluetooth.BluetoothAdapterStateWaiter", true, context.classLoader)
        val supplier =
            object : kotlin.jvm.functions.Function0<BluetoothAdapter?> {
                override fun invoke(): BluetoothAdapter? = throw SecurityException(marker)
            }
        val constructor = waiterClass.getDeclaredConstructor(kotlin.jvm.functions.Function0::class.java).apply { isAccessible = true }
        val waiter = constructor.newInstance(supplier)
        val method = waiterClass.getDeclaredMethod("waitForBluetoothToTurnOn", Continuation::class.java).apply { isAccessible = true }

        val state = suspendCoroutine<Int> { continuation ->
            val returned = method.invoke(waiter, continuation)
            if (returned !== COROUTINE_SUSPENDED) continuation.resume(returned as Int)
        }
        assertEquals("Synthetic permission failure must return the Android error state", BluetoothAdapter.ERROR, state)

        val deadline = SystemClock.elapsedRealtime() + 5_000L
        var appended = readAppended(logFile, startingLength)
        var afterLogcat = readLogcat(instrumentation)
        while (!appended.contains(expected) && SystemClock.elapsedRealtime() < deadline) {
            SystemClock.sleep(50L)
            appended = readAppended(logFile, startingLength)
            afterLogcat = readLogcat(instrumentation)
        }
        assertTrue("Fixed permission diagnostic should reach the configured private writer", appended.contains(expected))
        assertFalse("Synthetic exception detail must not reach the configured private writer", appended.contains(marker))
        assertFalse("Synthetic exception detail must not reach target process Logcat", afterLogcat.contains(marker))
        assertEquals("Release diagnostic must not be emitted to target process Logcat", before, countTargetMessage(afterLogcat, pid, expected))
    }

    private fun readAppended(file: File, startingLength: Long): String {
        if (!file.exists()) return ""
        val offset = if (file.length() < startingLength) 0L else startingLength
        return RandomAccessFile(file, "r").use { input ->
            input.seek(offset)
            ByteArray((input.length() - offset).toInt()).also(input::readFully).decodeToString()
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun countTargetMessage(logcat: String, pid: String, message: String): Int =
        logcat.lineSequence().count { it.contains(" $pid ") && it.contains(message) }
}
