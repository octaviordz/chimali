package com.chimali.security

import android.content.Context
import android.content.ContextWrapper
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.data.transport.AndroidFidoBleGattServerHost
import com.chimali.fido2.data.transport.BleSessionOwner
import java.io.File
import java.io.RandomAccessFile
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidBleGattHostStartupDiagnosticT122ProbeTest {
    @Test
    fun syntheticPermissionFailureUsesConfiguredWriters() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val marker = "SEC065_SYNTHETIC_BLUETOOTH_PERMISSION_T122"
        val fixedMessage = "AndroidFidoBleGattServerHost: GATT server startup failed"
        val fixedLinesBefore = instrumentation.readProcessLogcat().lineSequence().count { it.contains(fixedMessage) }
        val syntheticContext =
            object : ContextWrapper(context) {
                override fun getSystemService(name: String): Any? {
                    if (name == Context.BLUETOOTH_SERVICE) throw SecurityException(marker)
                    return super.getSystemService(name)
                }
            }
        val host = AndroidFidoBleGattServerHost(syntheticContext, BleSessionOwner())

        val result = host.start({}, { _, _ -> }, { _, _, _ -> }, {})

        assertFalse("Synthetic permission denial returns a failed start result", result.isSuccess)
        assertTrue("The returned synthetic failure is a SecurityException", result.exceptionOrNull() is SecurityException)
        var appended = logFile.readFrom(start)
        val deadline = System.currentTimeMillis() + 3_000
        while (!appended.contains(fixedMessage) && System.currentTimeMillis() < deadline) {
            Thread.sleep(50)
            appended = logFile.readFrom(start)
        }
        assertTrue("Configured private writer receives the fixed startup diagnostic", appended.contains(fixedMessage))
        assertFalse("Private writer omits synthetic permission details", appended.contains(marker))

        val logcat = instrumentation.readProcessLogcat()
        assertTrue("Configured Logcat receives the new fixed startup diagnostic", logcat.lineSequence().count { it.contains(fixedMessage) } > fixedLinesBefore)
        assertFalse("Logcat omits synthetic permission details", logcat.contains(marker))
        assertTrue("The test ran in the isolated diagnostic target", context.packageName.contains("diagnosticdebug"))
        host.stop()
    }

    private fun android.app.Instrumentation.readProcessLogcat(): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { file ->
            file.seek(offset)
            ByteArray((file.length() - offset).toInt()).also(file::readFully).decodeToString()
        }
    }
}
