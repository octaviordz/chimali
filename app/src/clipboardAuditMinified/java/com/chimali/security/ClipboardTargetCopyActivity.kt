package com.chimali.security

import android.app.Activity
import android.content.ClipDescription
import android.content.ClipboardManager
import android.content.Context
import android.os.Bundle
import android.os.SystemClock
import com.chimali.core.clipboard.AndroidClipboardManagerService
import com.chimali.core.clipboard.CLIPBOARD_CLEANUP_DELAY_MS
import com.chimali.core.clipboard.CleanupOutcome
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.MainScope
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.launch
import org.json.JSONObject
import org.koin.core.context.GlobalContext

/** Disposable-build-only foreground fixture for process-interruption clipboard evidence. */
class ClipboardTargetCopyActivity : Activity() {
    private val activityScope = MainScope()
    private var copyStarted = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
    }

    override fun onWindowFocusChanged(hasFocus: Boolean) {
        super.onWindowFocusChanged(hasFocus)
        if (!hasFocus || copyStarted) return
        copyStarted = true
        activityScope.launch { publishSyntheticCopy() }
    }

    @Suppress("TooGenericExceptionCaught") // The isolated audit target records sanitized setup failure classes.
    private suspend fun publishSyntheticCopy() {
        val runId = intent.getStringExtra(EXTRA_RUN_ID)
        if (runId.isNullOrBlank() || !RUN_ID_PATTERN.matches(runId)) {
            writeReceipt(runId ?: "invalid", "InvalidRunId")
            return
        }

        var failureStage = "resolve_clipboard_service"
        try {
            val service = GlobalContext.get().get<AndroidClipboardManagerService>()
            val copyCallStartedElapsedMs = SystemClock.elapsedRealtime()
            val syntheticPassword = "synthetic-observer-password-$runId".toCharArray()
            val receipt =
                try {
                    failureStage = "submit_synthetic_clip"
                    val copyResult = service.copySensitiveData("synthetic test", syntheticPassword)
                    failureStage = "read_copy_result"
                    copyResult.getOrThrow()
                } finally {
                    syntheticPassword.fill('\u0000')
                }
            failureStage = "read_primary_clip_description"
            val description =
                (getSystemService(Context.CLIPBOARD_SERVICE) as? ClipboardManager)?.primaryClipDescription
            failureStage = "verify_sensitive_metadata"
            check(description?.extras?.getBoolean(ClipDescription.EXTRA_IS_SENSITIVE, false) == true)
            failureStage = "verify_ownership_metadata"
            val ownershipToken = description?.extras?.getString(OWNERSHIP_TOKEN_KEY)
            check(!ownershipToken.isNullOrBlank())
            val copyCallReturnedElapsedMs = SystemClock.elapsedRealtime()
            val publicationElapsedMs = receipt.scheduledElapsedMs - CLIPBOARD_CLEANUP_DELAY_MS
            failureStage = "register_cleanup_observer"
            ClipboardAuditCleanupRecorder.observe(
                applicationContext,
                service,
                runId,
                receipt.generation,
                receipt.scheduledElapsedMs,
            )
            failureStage = "write_success_receipt"
            writeReceipt(
                runId,
                receipt.publication.name,
                receipt.generation,
                receipt.scheduledElapsedMs,
                publicationElapsedMs = publicationElapsedMs,
                copyCallStartedElapsedMs = copyCallStartedElapsedMs,
                copyCallReturnedElapsedMs = copyCallReturnedElapsedMs,
                ownershipToken = ownershipToken,
            )
        } catch (cancellation: CancellationException) {
            throw cancellation
        } catch (failure: Exception) {
            writeReceipt(
                runId,
                "CopyUnavailable",
                failureClass = failure.javaClass.simpleName,
                failureStage = failureStage,
            )
        }
    }

    private fun writeReceipt(
        runId: String,
        publication: String,
        generation: Long? = null,
        scheduledElapsedMs: Long? = null,
        publicationElapsedMs: Long? = null,
        copyCallStartedElapsedMs: Long? = null,
        copyCallReturnedElapsedMs: Long? = null,
        failureClass: String? = null,
        failureStage: String? = null,
        ownershipToken: String? = null,
    ) {
        val receipt =
            JSONObject()
                .put("runId", runId)
                .put("targetWindowFocused", hasWindowFocus())
                .put("publication", publication)
        generation?.let { receipt.put("generation", it) }
        scheduledElapsedMs?.let { receipt.put("scheduledElapsedMs", it) }
        publicationElapsedMs?.let { receipt.put("publicationElapsedMs", it) }
        copyCallStartedElapsedMs?.let { receipt.put("copyCallStartedElapsedMs", it) }
        copyCallReturnedElapsedMs?.let { receipt.put("copyCallReturnedElapsedMs", it) }
        failureClass?.let { receipt.put("failureClass", it) }
        failureStage?.let { receipt.put("failureStage", it) }
        ownershipToken?.let { receipt.put("ownershipToken", it) }
        getFileStreamPath("clipboard-target-ready-$runId.json").writeText(receipt.toString())
    }

    override fun onDestroy() {
        activityScope.cancel()
        super.onDestroy()
    }

    companion object {
        const val EXTRA_RUN_ID = "com.chimali.security.extra.RUN_ID"
        private const val OWNERSHIP_TOKEN_KEY = "com.chimali.clipboard.OWNERSHIP_TOKEN"
        private val RUN_ID_PATTERN = Regex("[A-Za-z0-9_-]{1,64}")
    }
}

/** Keeps audit-only status observation alive when the target activity is backgrounded. */
private object ClipboardAuditCleanupRecorder {
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)

    fun observe(
        context: Context,
        service: AndroidClipboardManagerService,
        runId: String,
        generation: Long,
        scheduledElapsedMs: Long,
    ) {
        scope.launch {
            service.cleanupStatuses.collect { statuses ->
                val status = statuses[generation] ?: return@collect
                if (status.outcome != CleanupOutcome.Pending) {
                    val outcome =
                        JSONObject()
                            .put("runId", runId)
                            .put("generation", generation)
                            .put("scheduledElapsedMs", scheduledElapsedMs)
                            .put("terminalStatusElapsedMs", SystemClock.elapsedRealtime())
                            .put("outcome", status.outcome.name)
                    context.getFileStreamPath("clipboard-target-outcome-$runId.json").writeText(outcome.toString())
                    service.acknowledge(generation)
                    cancel()
                }
            }
        }
    }
}
