package com.chimali.security

import android.os.Process
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.coverage.RoutineCoverageExcluded
import java.io.FileInputStream
import java.util.UUID
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/** Instrumentation preflight for observer separation and metadata-only controls. */
@RoutineCoverageExcluded
class ClipboardObserverIsolationTest {
    @Test
    fun observerUsesSeparateProcessAndMetadataOnlyControls() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val testPackage = instrumentation.context.packageName
        val targetPackage = instrumentation.targetContext.packageName
        val expectedToken = "control-${UUID.randomUUID()}"

        assertNotEquals("Observer must be installed as a separate test package", targetPackage, testPackage)

        try {
            val match =
                launchAndRead(
                    testPackage,
                    "control-${UUID.randomUUID()}",
                    ClipboardObserverActivity.MODE_CONTROL_MATCH,
                    expectedToken,
                )
            assertEquals(controlSummary(match), "marker-match", match.getString("capabilityControl"))
            assertEquals(true, match.getBoolean("capabilityControlOwnershipTokenPresent"))
            assertEquals(true, match.getBoolean("capabilityControlSensitiveFlagPresent"))
            assertEquals(controlSummary(match), true, match.getBoolean("capabilityControlSensitiveFlag"))
            assertNotEquals(
                "Observer must use its declared isolated process",
                Process.myPid(),
                match.getInt("observerPid"),
            )
            assertMetadataOnly(match)

            val mismatchRunId = "control-${UUID.randomUUID()}"
            val mismatch =
                launchAndRead(
                    testPackage,
                    mismatchRunId,
                    ClipboardObserverActivity.MODE_CONTROL_MISMATCH,
                    expectedToken,
                )
            assertEquals(controlSummary(mismatch), "replaced", mismatch.getString("capabilityControl"))
            assertEquals(true, mismatch.getBoolean("capabilityControlOwnershipTokenPresent"))
            assertEquals(true, mismatch.getBoolean("capabilityControlSensitiveFlagPresent"))
            assertEquals(controlSummary(mismatch), true, mismatch.getBoolean("capabilityControlSensitiveFlag"))
            assertNotEquals(
                "Observer must remain outside the target process",
                Process.myPid(),
                mismatch.getInt("observerPid"),
            )
            assertMetadataOnly(mismatch)

            val missing =
                launchAndRead(
                    testPackage,
                    "control-${UUID.randomUUID()}",
                    ClipboardObserverActivity.MODE_CONTROL_MISSING_SENSITIVE,
                    expectedToken,
                )
            assertEquals(controlSummary(missing), "marker-match", missing.getString("capabilityControl"))
            assertEquals(true, missing.getBoolean("capabilityControlOwnershipTokenPresent"))
            assertEquals(false, missing.getBoolean("capabilityControlSensitiveFlagPresent"))
            assertEquals(false, missing.getBoolean("capabilityControlSensitiveFlag"))
            assertMetadataOnly(missing)

            val falseFlag =
                launchAndRead(
                    testPackage,
                    "control-${UUID.randomUUID()}",
                    ClipboardObserverActivity.MODE_CONTROL_FALSE_SENSITIVE,
                    expectedToken,
                )
            assertEquals(controlSummary(falseFlag), "marker-match", falseFlag.getString("capabilityControl"))
            assertEquals(true, falseFlag.getBoolean("capabilityControlOwnershipTokenPresent"))
            assertEquals(true, falseFlag.getBoolean("capabilityControlSensitiveFlagPresent"))
            assertEquals(false, falseFlag.getBoolean("capabilityControlSensitiveFlag"))
            assertMetadataOnly(falseFlag)
        } finally {
            clearSyntheticClipIfStillOwned(testPackage, expectedToken)
        }
    }

    private fun launchAndRead(
        testPackage: String,
        runId: String,
        mode: String,
        expectedToken: String,
    ): JSONObject {
        val resultFileName = "clipboard-observer-result-$runId.json"
        val component = "$testPackage/${ClipboardObserverActivity::class.java.name}"
        val command =
            listOf(
                "am start -n",
                component,
                "--es ${ClipboardObserverActivity.EXTRA_RUN_ID}",
                runId,
                "--es ${ClipboardObserverActivity.EXTRA_MODE}",
                mode,
                "--es ${ClipboardObserverActivity.EXTRA_EXPECTED_TOKEN}",
                expectedToken,
            ).joinToString(" ")
        val start =
            shell(command)
        assertTrue(
            "Observer activity launch failed: $start",
            !start.contains("Error:") && !start.contains("Error type"),
        )

        val deadline = android.os.SystemClock.elapsedRealtime() + OBSERVER_RESULT_TIMEOUT_MS
        var lastOutput = ""
        try {
            while (android.os.SystemClock.elapsedRealtime() < deadline) {
                lastOutput = shell("run-as $testPackage cat files/$resultFileName")
                val record = runCatching { JSONObject(lastOutput) }.getOrNull()
                if (record != null) {
                    assertEquals("Observer result should match the requested run", runId, record.getString("runId"))
                    return record
                }
                Thread.sleep(100L)
            }
            throw AssertionError("Observer did not emit a result record: $lastOutput")
        } finally {
            shell("run-as $testPackage rm -f files/$resultFileName")
        }
    }

    private fun clearSyntheticClipIfStillOwned(
        testPackage: String,
        expectedToken: String,
    ) {
        for (token in listOf(expectedToken, MISMATCH_CONTROL_TOKEN)) {
            val cleanup =
                launchAndRead(
                    testPackage,
                    "cleanup-${UUID.randomUUID()}",
                    ClipboardObserverActivity.MODE_CLEAR_IF_OWNED,
                    token,
                )
            assertTrue(
                cleanup.getString("cleanupOutcome") in
                    setOf("clear-request-submitted", "skipped-replaced-or-absent", "skipped-ownership-unavailable"),
            )
        }

        for (token in listOf(expectedToken, MISMATCH_CONTROL_TOKEN)) {
            val observation =
                launchAndRead(
                    testPackage,
                    "cleanup-verify-${UUID.randomUUID()}",
                    ClipboardObserverActivity.MODE_OBSERVE,
                    token,
                )
            assertTrue(
                "Synthetic observer marker should no longer be current",
                observation.getString("classification") in setOf("absent", "replaced"),
            )
        }
    }

    private fun shell(command: String): String {
        val descriptor = InstrumentationRegistry.getInstrumentation().uiAutomation.executeShellCommand(command)
        return try {
            FileInputStream(descriptor.fileDescriptor).bufferedReader().use { it.readText() }
        } finally {
            descriptor.close()
        }
    }

    private fun assertMetadataOnly(record: JSONObject) {
        assertEquals(
            setOf(
                "runId",
                "elapsedRealtimeMs",
                "observerPid",
                "classification",
                "sensitiveFlag",
                "sensitiveFlagPresent",
                "ownershipTokenPresent",
                "windowFocused",
                "deviceLocked",
                "capabilityControl",
                "capabilityControlSensitiveFlag",
                "capabilityControlSensitiveFlagPresent",
                "capabilityControlOwnershipTokenPresent",
                "cleanupOutcome",
            ),
            record.keys().asSequence().toSet(),
        )
        assertEquals("not-requested", record.getString("cleanupOutcome"))
        assertTrue(record.getString("classification") in setOf("marker-match", "replaced", "absent", "inaccessible"))
        val sensitiveFlag = record.get("sensitiveFlag")
        assertTrue(sensitiveFlag == JSONObject.NULL || sensitiveFlag is Boolean)
        val capabilityControlSensitiveFlag = record.get("capabilityControlSensitiveFlag")
        assertTrue(capabilityControlSensitiveFlag == JSONObject.NULL || capabilityControlSensitiveFlag is Boolean)
        for (field in listOf(
            "sensitiveFlagPresent",
            "ownershipTokenPresent",
            "capabilityControlSensitiveFlagPresent",
            "capabilityControlOwnershipTokenPresent",
        )) {
            val value = record.get(field)
            assertTrue(value == JSONObject.NULL || value is Boolean)
        }
    }

    private fun controlSummary(record: JSONObject): String =
        "control=${record.optString("capabilityControl")}, " +
            "tokenKeyPresent=${record.opt("capabilityControlOwnershipTokenPresent")}, " +
            "sensitivityKeyPresent=${record.opt("capabilityControlSensitiveFlagPresent")}, " +
            "sensitive=${record.opt("capabilityControlSensitiveFlag")}, " +
            "focused=${record.opt("windowFocused")}, locked=${record.opt("deviceLocked")}"

    private companion object {
        const val OBSERVER_RESULT_TIMEOUT_MS = 60_000L
        const val MISMATCH_CONTROL_TOKEN = "deliberately-different-observer-control"
    }
}
