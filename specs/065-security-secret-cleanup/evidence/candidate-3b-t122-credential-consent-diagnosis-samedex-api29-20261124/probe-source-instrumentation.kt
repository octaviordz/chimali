package com.chimali.security

import android.net.Uri
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.BufferedReader
import java.io.InputStreamReader
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Calls the same-DEX release probe through a stable Android ContentProvider API. */
@RunWith(AndroidJUnit4::class)
class T122DiagnosticReleaseSameDexProbeTest {
    @Test
    fun aggregateFailureDiagnosticsSurviveDiagnosticReleaseR8() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_SAMEDEX_RELEASE_API29_20261124C"
        val authority = "${context.packageName}.t122probe"
        val result = requireNotNull(
            context.contentResolver.call(
                Uri.parse("content://$authority"),
                "run-credential-repository-aggregate-failures",
                null,
                android.os.Bundle().apply { putString("syntheticMarker", marker) },
            ),
        )
        assertTrue("In-app provider completed all repository assertions", result.getBoolean("passed"))
        assertFalse("Target is non-debuggable", result.getBoolean("target_debuggable"))
        val privateOutput = requireNotNull(result.getString("private_output"))
        assertFalse("Private writer omits synthetic exception marker", privateOutput.contains(marker))
        @Suppress("DEPRECATION")
        val fixedMessages = requireNotNull(result.getStringArrayList("fixed_messages"))
        val consentFixtureConstructed = result.getBoolean("consent_fixture_constructed")
        val consentFailureKind = result.getString("consent_fixture_failure_kind")
        val plainRpPatternMatches = result.getBoolean("plain_rp_pattern_matches")
        val sensitiveRpPatternMatches = result.getBoolean("sensitive_rp_pattern_matches")
        assertTrue("Consent fixture must be constructed before repository invocation; validation kind=$consentFailureKind, plain RP regex=$plainRpPatternMatches, sensitive RP regex=$sensitiveRpPatternMatches", consentFixtureConstructed)
        fixedMessages.forEach { message -> assertTrue("Private writer contains fixed diagnostic: $message", privateOutput.contains(message)) }

        val pid = result.getInt("target_pid")
        val processLogcat = instrumentation.readShellOutput("logcat -d --pid=$pid -v threadtime")
        assertFalse("Target process Logcat omits synthetic exception marker", processLogcat.contains(marker))
        val fidoLogcat = processLogcat.lineSequence().filter { " $pid " in it && " Fido2:" in it }.toList()
        assertTrue("Release Fido2 logger omits fixed repository messages from Logcat", fixedMessages.none { message -> fidoLogcat.any { it.contains(message) } })
        val sqliteLogcat = instrumentation.readShellOutput("logcat -d -v threadtime --pid=$pid -s SQLiteLog:E")
        val sqliteMarker = "${marker}_RP_NAME"
        val sqliteHex = sqliteMarker.encodeToByteArray().joinToString("") { byte -> "%02X".format(byte) }
        val sqliteLines = sqliteLogcat.lineSequence().filter { " $pid " in it && "SQLiteLog" in it }.toList()
        assertTrue("PID-scoped platform SQLiteLog recorded selected failures", sqliteLines.isNotEmpty())
        assertTrue("Platform SQLiteLog omits synthetic marker and uppercase hex", sqliteLines.none { it.contains(marker) || it.contains(sqliteHex) })

        Log.i("T122SameDexCapture", "PRIVATE_WRITER_BEGIN\n$privateOutput\nPRIVATE_WRITER_END")
        Log.i("T122SameDexCapture", "LOGCAT_BEGIN\npid=$pid target_debuggable=false consent_fixture_constructed=$consentFixtureConstructed fido_tag_lines=${fidoLogcat.size} marker_present=${processLogcat.contains(marker)}\n" + fixedMessages.joinToString("\n") { message -> "$message present=${fidoLogcat.any { it.contains(message) }}" })
        Log.i("T122SameDexCapture", "SQLITE_LOGCAT_BEGIN\npid=$pid lines=${sqliteLines.size} marker_matches=0\n" + sqliteLines.joinToString("\n"))
    }

    private fun android.app.Instrumentation.readShellOutput(command: String): String {
        val descriptor: ParcelFileDescriptor = uiAutomation.executeShellCommand(command)
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
