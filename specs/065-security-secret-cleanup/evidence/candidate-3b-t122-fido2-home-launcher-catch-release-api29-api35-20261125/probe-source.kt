package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.FileInputStream
import java.util.concurrent.TimeUnit
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2HomeDiscoverabilityReleaseProbeTest {
    @Test
    fun helperWritesFixedDiagnosticToPrivateFileWithoutLogcatOrExceptionText() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertFalse(
            "The target must be non-debuggable diagnosticRelease",
            context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0,
        )
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startupDeadline = System.currentTimeMillis() + 5_000L
        var currentLog = readFrom(logFile, 0L)
        while (!currentLog.contains(RELEASE_STARTUP_MARKER) && System.currentTimeMillis() < startupDeadline) {
            Thread.sleep(100L)
            currentLog = readFrom(logFile, 0L)
        }
        assertTrue("Release application must initialize its configured private writer", currentLog.contains(RELEASE_STARTUP_MARKER))

        val runId = "SEC065_RUN_HOME_DISCOVERY_RELEASE_${System.currentTimeMillis()}"
        val marker = "SEC065_SYNTHETIC_EXCEPTION_${System.currentTimeMillis()}"
        val fixedMessage = "Fido2HomeScreen: SecurityException launching discoverability"
        val startingLength = logFile.length()
        try {
            Log.i(TEST_TAG, "$runId-BEGIN")
            val helper =
                Class.forName("com.chimali.fido2.presentation.ui.Fido2HomeScreenKt")
                    .getDeclaredMethod("logDiscoverabilityLaunchFailure", SecurityException::class.java)
                    .apply { isAccessible = true }
            helper.invoke(null, SecurityException("password=$marker"))
            Log.i(TEST_TAG, "$runId-END")

            val appended = readFrom(logFile, startingLength)
            assertTrue("The fixed diagnostic must reach release private storage", appended.contains(fixedMessage))
            assertFalse("The synthetic exception text must not reach release private storage", appended.contains(marker))

            val logcat = instrumentation.readLogcatForProcess(Process.myPid())
            val begin = logcat.lastIndexOf("$runId-BEGIN")
            val end = logcat.indexOf("$runId-END", begin + runId.length + 6)
            assertTrue("Process-filtered Logcat must contain the test start marker", begin >= 0)
            assertTrue("Process-filtered Logcat must contain the test end marker", end > begin)
            val segment = logcat.substring(begin, end)
            assertFalse("The fixed Fido2HomeScreen diagnostic must not reach release Logcat", segment.contains(fixedMessage))
            assertFalse("The synthetic exception text must not reach release Logcat", segment.contains(marker))
        } finally {
            Log.i(TEST_TAG, "$runId-CLEANUP")
        }
    }

    private fun readFrom(file: File, start: Long): String {
        if (!file.exists() || file.length() <= start) return ""
        FileInputStream(file).use { input ->
            input.skip(start)
            ByteArrayOutputStream().use { output ->
                input.copyTo(output)
                return output.toString(Charsets.UTF_8.name())
            }
        }
    }

    private fun android.app.Instrumentation.readLogcatForProcess(pid: Int): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 500 --pid $pid -v raw")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val TEST_TAG = "SEC065-Home-Release-Probe"
        const val RELEASE_STARTUP_MARKER = "Registering bundled BouncyCastle provider"
    }

    @Test
    fun launcherSecurityExceptionUsesSanitizedCatchPath() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val marker = "SEC065_SYNTHETIC_LAUNCH_EXCEPTION_${System.currentTimeMillis()}"
        val runId = "SEC065_RUN_HOME_LAUNCH_FAILURE_${System.currentTimeMillis()}"
        val fixedMessage = "Fido2HomeScreen: SecurityException launching discoverability"
        val startingLength = logFile.length()
        val errorCallback = java.util.concurrent.atomic.AtomicBoolean(false)
        val launcher = ThrowingDiscoverabilityLauncher(SecurityException("password=$marker"))
        try {
            Log.i(TEST_TAG, "$runId-BEGIN")
            val launch =
                Class.forName("com.chimali.fido2.presentation.ui.Fido2HomeScreenKt")
                    .getDeclaredMethod(
                        "launchDiscoverability",
                        androidx.activity.result.ActivityResultLauncher::class.java,
                        kotlin.jvm.functions.Function0::class.java,
                    ).apply { isAccessible = true }
            launch.invoke(null, launcher, { errorCallback.set(true) })
            Log.i(TEST_TAG, "$runId-END")

            assertTrue("The launchDiscoverability catch path must invoke its error callback", errorCallback.get())
            val appended = readFrom(logFile, startingLength)
            assertTrue("The fixed diagnostic must reach release private storage", appended.contains(fixedMessage))
            assertFalse("The synthetic exception text must not reach release private storage", appended.contains(marker))

            val logcat = instrumentation.readLogcatForProcess(Process.myPid())
            val begin = logcat.lastIndexOf("$runId-BEGIN")
            val end = logcat.indexOf("$runId-END", begin + runId.length + 6)
            assertTrue("Process-filtered Logcat must contain the test start marker", begin >= 0)
            assertTrue("Process-filtered Logcat must contain the test end marker", end > begin)
            val segment = logcat.substring(begin, end)
            assertFalse("The fixed diagnostic must not reach release Logcat", segment.contains(fixedMessage))
            assertFalse("The synthetic exception text must not reach release Logcat", segment.contains(marker))
        } finally {
            Log.i(TEST_TAG, "$runId-CLEANUP")
        }
    }

    private class ThrowingDiscoverabilityLauncher(private val failure: SecurityException) :
        androidx.activity.result.ActivityResultLauncher<android.content.Intent>() {
        override fun launch(input: android.content.Intent) {
            throw failure
        }

        override fun launch(input: android.content.Intent, options: androidx.core.app.ActivityOptionsCompat?) {
            throw failure
        }

        override fun unregister() = Unit

        override val contract: androidx.activity.result.contract.ActivityResultContract<android.content.Intent, *>
            get() =
                object : androidx.activity.result.contract.ActivityResultContract<android.content.Intent, Unit>() {
                override fun createIntent(context: android.content.Context, input: android.content.Intent) = input
                override fun parseResult(resultCode: Int, intent: android.content.Intent?) = Unit
            }
    }
}




