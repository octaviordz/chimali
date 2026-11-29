package com.chimali.security

import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import java.io.RandomAccessFile
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class T122ProseScrubberDiagnosticTest {
    @Test
    fun proseSensitiveValuesAreRedactedInConfiguredDebugFileAndLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        val runId = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticRunId"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        require(runId.matches(Regex("SEC065_RUN_[A-Z0-9_]{12,64}")))

        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val passwordMessage = "SEC065 run=$runId password is $marker and-more=$marker"
        val seedMessage = "SEC065 run=$runId seed was $marker; suffix=$marker"
        Logger.log(Severity.Info, "Fido2", null, passwordMessage)
        Logger.log(Severity.Warn, "Fido2", null, seedMessage)

        val appended = logFile.readFrom(start)
        val passwordOutput = "run=$runId password=[REDACTED]"
        val seedOutput = "run=$runId seed=[REDACTED]"
        assertTrue("The configured debug file must contain the redacted prose password", appended.contains(passwordOutput))
        assertTrue("The configured debug file must contain the redacted prose seed", appended.contains(seedOutput))
        assertFalse("Synthetic values and suffixes must be absent from the configured debug file", appended.contains(marker) || appended.contains("and-more") || appended.contains("suffix="))

        val logcat = instrumentation.readFilteredLogcat(runId)
        assertTrue("Debug Logcat must contain the redacted prose password", logcat.contains(passwordOutput))
        assertTrue("Debug Logcat must contain the redacted prose seed", logcat.contains(seedOutput))
        assertFalse("Synthetic values and suffixes must be absent from debug Logcat", logcat.contains(marker) || logcat.contains("and-more") || logcat.contains("suffix="))
    }

    @Test
    fun proseSensitiveValuesAreRedactedInConfiguredReleaseFileAndOmittedFromLogcat() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        val runId = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticRunId"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        require(runId.matches(Regex("SEC065_RUN_[A-Z0-9_]{12,64}")))
        assertTrue(
            "The diagnosticRelease target must not be debuggable",
            context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE == 0,
        )

        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        Logger.log(Severity.Info, "Fido2", null, "SEC065 run=$runId password is $marker and-more=$marker")
        Logger.log(Severity.Warn, "Fido2", null, "SEC065 run=$runId seed was $marker; suffix=$marker")

        val deadline = System.currentTimeMillis() + 5_000L
        var appended = logFile.readFrom(start)
        while (
            (!appended.contains("password=[REDACTED]") || !appended.contains("seed=[REDACTED]")) &&
                System.currentTimeMillis() < deadline
        ) {
            Thread.sleep(100L)
            appended = logFile.readFrom(start)
        }
        assertTrue(
            "Release prose password must reach the configured private file in redacted form",
            appended.contains("run=$runId password=[REDACTED]"),
        )
        assertTrue(
            "Release prose seed must reach the configured private file in redacted form",
            appended.contains("run=$runId seed=[REDACTED]"),
        )
        assertFalse(
            "Release private-file output must omit synthetic values and suffixes",
            appended.contains(marker) || appended.contains("and-more") || appended.contains("suffix="),
        )

        val logcat = instrumentation.readFilteredLogcat(runId)
        assertFalse("Release prose diagnostics must be omitted from Logcat", logcat.contains(runId))
        assertFalse("Release Logcat must omit the synthetic marker", logcat.contains(marker))
    }

    private fun java.io.File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { stream ->
            stream.seek(offset)
            ByteArray((stream.length() - offset).toInt()).also(stream::readFully).decodeToString()
        }
    }

    private fun android.app.Instrumentation.readFilteredLogcat(runId: String): String {
        val descriptor = uiAutomation.executeShellCommand(
            "logcat -d --pid=${android.os.Process.myPid()} -t 500 -v brief",
        )
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().useLines { lines ->
            lines.filter { it.contains(runId) }.joinToString(System.lineSeparator())
        }
    }
}
