package com.chimali.security

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.os.ParcelFileDescriptor
import android.os.SystemClock
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.io.IOException
import java.util.UUID
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import java.util.concurrent.atomic.AtomicReference
import org.json.JSONException
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises the release-derived, non-debuggable clipboard audit target with synthetic data only. */
@RunWith(AndroidJUnit4::class)
class ClipboardTargetMinifiedLifecycleTest {
    @Test
    fun minifiedTargetPublishesSensitiveClipAndRecordsScheduledCleanupOutcome() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val target = instrumentation.targetContext
        val testContext = instrumentation.context
        val runId = "minified-${UUID.randomUUID()}"
        val expectedToken = "synthetic-token-$runId"
        val targetReadyFile = "clipboard-target-ready-$runId.json"
        val targetOutcomeFile = "clipboard-target-outcome-$runId.json"
        val preflightRunId = "$runId-preflight"
        val publishedRunId = "$runId-published"
        val cleanupRunId = "$runId-cleanup"
        val postCleanupRunId = "$runId-post-cleanup"

        try {
            val preflight = observe(testContext, preflightRunId, expectedToken)
            val preflightClassification = preflight.getString("classification")
            val preflightMessage =
                "Clipboard must be observably empty before the synthetic lifecycle run; " +
                    "current state was $preflightClassification"
            assumeTrue(
                preflightMessage,
                preflightClassification == "absent",
            )

            target.openFileOutput(ClipboardTargetCopyActivity.TARGET_TOKEN_FILE, Context.MODE_PRIVATE).use { stream ->
                stream.write(expectedToken.toByteArray(Charsets.UTF_8))
            }

            val start =
                executeShell(
                    instrumentation,
                    "am start -n ${target.packageName}/${ClipboardTargetCopyActivity::class.java.name} " +
                        "--es ${ClipboardTargetCopyActivity.EXTRA_RUN_ID} $runId",
                )
            assertTrue("Minified target activity failed to launch: $start", !start.contains("Error:"))

            val ready = awaitJson(target, targetReadyFile)
            assertEquals(runId, ready.getString("runId"))
            assertEquals(true, ready.getBoolean("targetWindowFocused"))
            assertEquals("MetadataConfirmed", ready.getString("publication"))

            val published = observe(testContext, publishedRunId, expectedToken)
            assertEquals("marker-match", published.getString("classification"))
            assertEquals(true, published.getBoolean("sensitiveFlagPresent"))
            assertEquals(true, published.getBoolean("sensitiveFlag"))
            assertEquals(true, published.getBoolean("ownershipTokenPresent"))

            val scheduledAt = ready.getLong("scheduledElapsedMs")
            val waitMs = (scheduledAt - SystemClock.elapsedRealtime()).coerceAtLeast(0L) + CLEANUP_OBSERVATION_GRACE_MS
            Thread.sleep(waitMs)

            val outcome = awaitJson(target, targetOutcomeFile)
            assertEquals(runId, outcome.getString("runId"))
            assertEquals(ready.getLong("generation"), outcome.getLong("generation"))
            assertTrue(
                "Unexpected scheduled cleanup outcome: ${outcome.getString("outcome")}",
                outcome.getString("outcome") in TERMINAL_OUTCOMES,
            )
            assertTrue(outcome.getLong("terminalStatusElapsedMs") >= scheduledAt)

            val cleanup = observe(testContext, cleanupRunId, expectedToken, MODE_CLEAR_IF_OWNED)
            assertTrue(cleanup.getString("cleanupOutcome") in OBSERVER_CLEANUP_OUTCOMES)
            val afterCleanup = observe(testContext, postCleanupRunId, expectedToken)
            assertTrue(
                "Synthetic marker remained after ownership-checked cleanup: ${afterCleanup.getString(
                    "classification",
                )}",
                afterCleanup.getString("classification") in setOf("absent", "replaced"),
            )
        } finally {
            // The observer clears only when the current metadata still identifies this synthetic clip.
            runCatching { observe(testContext, "$runId-final-cleanup", expectedToken, MODE_CLEAR_IF_OWNED) }
            target.deleteFile(ClipboardTargetCopyActivity.TARGET_TOKEN_FILE)
            target.deleteFile(targetReadyFile)
            target.deleteFile(targetOutcomeFile)
        }
    }

    private fun observe(
        context: Context,
        runId: String,
        expectedToken: String,
        mode: String = MODE_OBSERVE,
    ): JSONObject {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val receiverContext = instrumentation.targetContext
        val result = AtomicReference<JSONObject?>()
        val latch = CountDownLatch(1)
        val receiver =
            object : BroadcastReceiver() {
                override fun onReceive(
                    receiverContext: Context,
                    intent: Intent,
                ) {
                    val json = intent.getStringExtra(ClipboardObserverActivity.EXTRA_RESULT_JSON) ?: return
                    val record = runCatching { JSONObject(json) }.getOrNull() ?: return
                    if (record.optString("runId") == runId) {
                        result.set(record)
                        latch.countDown()
                    }
                }
            }
        receiverContext.registerReceiver(
            receiver,
            IntentFilter(ClipboardObserverActivity.ACTION_OBSERVER_RESULT),
            Context.RECEIVER_NOT_EXPORTED,
        )
        try {
            val observer = "${context.packageName}/com.chimali.security.ClipboardObserverActivity"
            val output =
                executeShell(
                    instrumentation,
                    listOf(
                        "am start -n $observer",
                        "--es $EXTRA_RUN_ID $runId",
                        "--es $EXTRA_MODE $mode",
                        "--es $EXTRA_EXPECTED_TOKEN $expectedToken",
                        "--es ${ClipboardObserverActivity.EXTRA_RESULT_TRANSPORT} " +
                            ClipboardObserverActivity.RESULT_TRANSPORT_BROADCAST,
                        "--es ${ClipboardObserverActivity.EXTRA_RESULT_PACKAGE} " + receiverContext.packageName,
                    ).joinToString(" "),
                )
            assertTrue(
                "Clipboard observer failed to launch: $output",
                !output.contains("Error:") && !output.contains("Error type"),
            )
            assertTrue(
                "Timed out waiting for metadata-only observer broadcast",
                latch.await(RECEIPT_TIMEOUT_MS, TimeUnit.MILLISECONDS),
            )
            return requireNotNull(result.get())
        } finally {
            receiverContext.unregisterReceiver(receiver)
        }
    }

    private fun executeShell(
        instrumentation: android.app.Instrumentation,
        command: String,
    ): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand(command)
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).use { input ->
            input.bufferedReader().use { it.readText() }
        }
    }

    private fun awaitJson(
        context: Context,
        fileName: String,
    ): JSONObject {
        val deadline = SystemClock.elapsedRealtime() + RECEIPT_TIMEOUT_MS
        var lastFailure: Throwable? = null
        while (SystemClock.elapsedRealtime() < deadline) {
            try {
                context.openFileInput(fileName).use { input ->
                    return JSONObject(input.bufferedReader().use { it.readText() })
                }
            } catch (failure: IOException) {
                lastFailure = failure
                Thread.sleep(POLL_INTERVAL_MS)
            } catch (failure: JSONException) {
                lastFailure = failure
                Thread.sleep(POLL_INTERVAL_MS)
            }
        }
        throw AssertionError("Timed out waiting for $fileName", lastFailure)
    }

    private companion object {
        const val EXTRA_RUN_ID = "com.chimali.security.extra.RUN_ID"
        const val EXTRA_MODE = "com.chimali.security.extra.MODE"
        const val EXTRA_EXPECTED_TOKEN = "com.chimali.security.extra.EXPECTED_TOKEN"
        const val MODE_OBSERVE = "observe"
        const val MODE_CLEAR_IF_OWNED = "clear-if-owned"
        const val RECEIPT_TIMEOUT_MS = 10_000L
        const val POLL_INTERVAL_MS = 100L
        const val CLEANUP_OBSERVATION_GRACE_MS = 2_000L
        val TERMINAL_OUTCOMES =
            setOf(
                "ClearRequestSubmitted",
                "ClearRejected",
                "SkippedReplaced",
                "SkippedOwnershipUnavailable",
                "Interrupted",
                "Abandoned",
            )
        val OBSERVER_CLEANUP_OUTCOMES =
            setOf("clear-request-submitted", "skipped-replaced-or-absent", "skipped-ownership-unavailable")
    }
}
