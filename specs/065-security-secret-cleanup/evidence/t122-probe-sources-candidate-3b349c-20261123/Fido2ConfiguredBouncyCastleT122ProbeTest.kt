package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import java.io.File
import java.io.RandomAccessFile
import java.security.Provider
import java.security.Security
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class Fido2ConfiguredBouncyCastleT122ProbeTest {
    @Test
    fun initializerWarmupUsesConfiguredWritersWithoutProviderDescription() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val marker = "T122_SYNTHETIC_BC_PROVIDER_DESCRIPTION_7F3A"
        val previousProvider = Security.getProvider("BC")
        val syntheticProvider = object : Provider("BC", 1.0, marker) {}
        try {
            Security.removeProvider("BC")
            Security.insertProviderAt(syntheticProvider, 1)
            Fido2Initializer.init(context)
            val expected = "Registering bundled BouncyCastle provider (replacing existing: true)"
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var appended = logFile.readFrom(startingLength)
            while (!appended.contains(expected) && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(100L)
                appended = logFile.readFrom(startingLength)
            }
            assertTrue("Fido2Initializer warm-up must emit the BouncyCastle replacement label to its private file", appended.contains(expected))
            assertFalse("Synthetic provider description must not appear in the private file", appended.contains(marker))

            val currentPid = Process.myPid().toString()
            val logcat = readLogcat(instrumentation)
            val emittedLine = logcat.lineSequence().firstOrNull { line ->
                line.contains(" $currentPid ") && line.contains(expected)
            }
            assertTrue("Fido2Initializer warm-up diagnostic must appear in this process Logcat", emittedLine != null)
            assertFalse("Synthetic provider description must not appear in this process Logcat", logcat.lineSequence().filter { it.contains(" $currentPid ") }.any { it.contains(marker) })
        } finally {
            Security.removeProvider("BC")
            previousProvider?.let { Security.insertProviderAt(it, 1) }
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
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
