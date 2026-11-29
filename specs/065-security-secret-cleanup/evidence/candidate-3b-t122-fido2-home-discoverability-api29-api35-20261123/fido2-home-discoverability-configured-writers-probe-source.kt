package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.io.RandomAccessFile
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2HomeDiscoverabilityDiagnosticT122ProbeTest {
    @Test
    fun discoverabilityFailureUsesFixedConfiguredDiagnostics() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val fixedMessage = "Fido2HomeScreen: SecurityException launching discoverability"
        val marker = "SEC065_SYNTHETIC_DISCOVERABILITY_EXCEPTION_T122"
        val fixedLinesBefore = instrumentation.readProcessLogcat().lineSequence().count { it.contains(fixedMessage) }
        val owner = Class.forName("com.chimali.fido2.presentation.ui.Fido2HomeScreenKt")
        val failure = owner.getDeclaredMethod("logDiscoverabilityLaunchFailure", SecurityException::class.java)
        failure.isAccessible = true

        failure.invoke(null, SecurityException(marker))

        var appended = logFile.readFrom(start)
        val deadline = System.currentTimeMillis() + 3_000
        while (!appended.contains(fixedMessage) && System.currentTimeMillis() < deadline) {
            Thread.sleep(50)
            appended = logFile.readFrom(start)
        }
        assertTrue("Configured private writer records the fixed failure", appended.contains(fixedMessage))
        assertFalse("Private writer omits SecurityException detail", appended.contains(marker))

        val logcat = instrumentation.readProcessLogcat()
        assertTrue("This callback adds a configured Logcat record", logcat.lineSequence().count { it.contains(fixedMessage) } > fixedLinesBefore)
        assertFalse("Logcat omits SecurityException detail", logcat.contains(marker))
        assertTrue("The test ran in the isolated diagnostic target", context.packageName.contains("diagnosticdebug"))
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
