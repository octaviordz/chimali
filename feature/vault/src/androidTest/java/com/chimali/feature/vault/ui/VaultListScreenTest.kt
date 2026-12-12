package com.chimali.feature.vault.ui

import android.content.ClipDescription
import android.content.ClipboardManager
import android.content.Context
import android.os.Bundle
import android.os.SystemClock
import androidx.activity.ComponentActivity
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.semantics.SemanticsProperties
import androidx.compose.ui.test.SemanticsMatcher
import androidx.compose.ui.test.assert
import androidx.compose.ui.test.assertHasClickAction
import androidx.compose.ui.test.hasText
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.clipboard.AndroidClipboardManagerService
import com.chimali.core.clipboard.PublicationStatus
import com.chimali.feature.vault.api.VaultItem
import com.chimali.feature.vault.api.VaultType
import com.chimali.feature.vault.internal.payload.PasswordPayload
import java.util.UUID
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test

/**
 * T143 — Accessibility tests for [VaultListScreen].
 */
class VaultListScreenTest {
    @get:Rule
    val composeTestRule = createAndroidComposeRule<ComponentActivity>()

    @Test
    fun simpleSmokeTest() {
        composeTestRule.setContent {
            androidx.compose.material3.Text("Hello World")
        }
        composeTestRule.onNodeWithText("Hello World").assertExists()
    }

    @Test
    fun passwordDetailSmokeTest() {
        val payload = PasswordPayload("entry", "user".toCharArray(), "synthetic-secret".toCharArray(), "uri")
        composeTestRule.setContent {
            MaterialTheme {
                PasswordDetailScreen(
                    payload = payload,
                    onEdit = {},
                    onDelete = {},
                    onBack = {},
                    onCopyPassword = {},
                    onCopyMessage = {},
                )
            }
        }
        composeTestRule.onNodeWithContentDescription("Copy password").assertExists()
    }

    @Test
    fun passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds() {
        val service = AndroidClipboardManagerService(composeTestRule.activity)
        val clipboard = composeTestRule.activity.getSystemService(Context.CLIPBOARD_SERVICE) as ClipboardManager
        val syntheticToken = UUID.randomUUID().toString()
        val tokenField = AndroidClipboardManagerService::class.java.getDeclaredField("ownershipTokenSource")
        tokenField.isAccessible = true
        tokenField.set(service, { syntheticToken })
        var copyMessage by mutableStateOf<String?>(null)
        var receiptGeneration by mutableStateOf<Long?>(null)
        var publicationStatus by mutableStateOf<PublicationStatus?>(null)
        var publicationElapsedMs by mutableStateOf<Long?>(null)
        val syntheticPassword = "synthetic-secret-${UUID.randomUUID()}"
        val payload = PasswordPayload("entry", "user".toCharArray(), syntheticPassword.toCharArray(), "uri")
        composeTestRule.setContent {
            MaterialTheme {
                PasswordDetailScreen(
                    payload = payload,
                    onEdit = {},
                    onDelete = {},
                    onBack = {},
                    onCopyPassword = { copy ->
                        val result = runBlocking { service.copySensitiveData("Password", copy) }
                        copy.fill('\u0000')
                        copyMessage =
                            result.fold(
                                onSuccess = { receipt ->
                                    receiptGeneration = receipt.generation
                                    publicationStatus = receipt.publication
                                    publicationElapsedMs = SystemClock.elapsedRealtime()
                                    if (receipt.publication == PublicationStatus.MetadataConfirmed) {
                                        "Password copied. We'll try to clear the clipboard in 30 seconds."
                                    } else {
                                        "Copy couldn't be confirmed. If copied, we'll try to clear it in 30 seconds."
                                    }
                                },
                                onFailure = { "Unable to copy password to clipboard." },
                            )
                    },
                    copyMessage = copyMessage,
                    onCopyMessage = {},
                )
            }
        }
        val clickElapsedMs = SystemClock.elapsedRealtime()
        composeTestRule.onNodeWithContentDescription("Copy password").performClick()

        fun syntheticPasswordRemainsOnClipboard(): Boolean {
            val extras = clipboard.primaryClipDescription?.extras ?: return false
            return extras.getString("com.chimali.clipboard.OWNERSHIP_TOKEN") == syntheticToken
        }

        try {
            composeTestRule.waitUntil(timeoutMillis = 5_000) { copyMessage != null }
            composeTestRule.onNodeWithText(requireNotNull(copyMessage)).assertExists()
            val generation = requireNotNull(receiptGeneration)
            val publication = requireNotNull(publicationStatus)
            val initialMetadata = runCatching { clipboard.primaryClipDescription?.extras }.getOrNull()
            InstrumentationRegistry.getInstrumentation().sendStatus(
                2,
                Bundle().apply {
                    putString("clipboard_event", "publication")
                    putString("publication_status", publication.toString())
                    // Synthetic correlation token only, so a later separate-process observer can
                    // classify the clip without reading or recording clipboard text.
                    putString("observer_expected_token", syntheticToken)
                    putLong("click_elapsed_ms", clickElapsedMs)
                    putLong("publication_elapsed_ms", requireNotNull(publicationElapsedMs))
                    putBoolean("metadata_readable", initialMetadata != null)
                    putBoolean(
                        "ownership_token_matches",
                        initialMetadata?.getString("com.chimali.clipboard.OWNERSHIP_TOKEN") == syntheticToken,
                    )
                    putBoolean(
                        "sensitivity_key_present",
                        initialMetadata?.containsKey(ClipDescription.EXTRA_IS_SENSITIVE) == true,
                    )
                    putBoolean(
                        "sensitive_flag",
                        initialMetadata?.getBoolean(ClipDescription.EXTRA_IS_SENSITIVE) == true,
                    )
                },
            )
            if (publication == PublicationStatus.MetadataConfirmed) {
                val metadata = clipboard.primaryClipDescription?.extras
                if (metadata?.getString("com.chimali.clipboard.OWNERSHIP_TOKEN") == syntheticToken) {
                    assertTrue(metadata.getBoolean(ClipDescription.EXTRA_IS_SENSITIVE))
                }
                assertTrue(requireNotNull(copyMessage).startsWith("Password copied."))
            } else {
                assertTrue(requireNotNull(copyMessage).startsWith("Copy couldn't be confirmed."))
            }
            composeTestRule.waitUntil(timeoutMillis = 40_000) {
                service.cleanupStatuses.value[generation]?.outcome?.let {
                    it != com.chimali.core.clipboard.CleanupOutcome.Pending
                } == true
            }
            val cleanupOutcome = service.cleanupStatuses.value[generation]?.outcome
            InstrumentationRegistry.getInstrumentation().sendStatus(
                2,
                Bundle().apply {
                    putString("clipboard_event", "cleanup-observed")
                    putString("cleanup_outcome", cleanupOutcome.toString())
                    putLong("cleanup_observed_elapsed_ms", SystemClock.elapsedRealtime())
                },
            )
            assertTrue(
                "Unexpected cleanup outcome for $publication: $cleanupOutcome",
                cleanupOutcome in
                    setOf(
                        com.chimali.core.clipboard.CleanupOutcome.ClearRequestSubmitted,
                        com.chimali.core.clipboard.CleanupOutcome.SkippedReplaced,
                        com.chimali.core.clipboard.CleanupOutcome.SkippedOwnershipUnavailable,
                        com.chimali.core.clipboard.CleanupOutcome.ClearRejected,
                    ),
            )
            if (cleanupOutcome == com.chimali.core.clipboard.CleanupOutcome.ClearRequestSubmitted) {
                composeTestRule.waitUntil(timeoutMillis = 5_000) { !syntheticPasswordRemainsOnClipboard() }
                assertTrue(
                    "Synthetic password remains on clipboard after cleanup",
                    !syntheticPasswordRemainsOnClipboard(),
                )
            }
        } finally {
            // This test owns only its exact synthetic marker. Leave unrelated clip contents intact.
            if (syntheticPasswordRemainsOnClipboard()) clipboard.clearPrimaryClip()
        }
    }

    @Test
    fun vaultList_titleIsHeading() {
        composeTestRule.setContent {
            MaterialTheme {
                VaultListScreen(
                    items = emptyList(),
                    labels = emptyList(),
                    selectedLabelId = null,
                    onItemClick = {},
                    onAddClick = {},
                    onLabelFilterClick = {},
                    onManageLabelsClick = {},
                )
            }
        }

        composeTestRule
            .onNodeWithText("Credentials Vault")
            .assert(SemanticsMatcher.expectValue(SemanticsProperties.Heading, Unit))
    }

    @Test
    fun vaultItemRow_mergedDescendants() {
        val testItem =
            VaultItem(
                id = UUID.randomUUID(),
                type = VaultType.PASSWORD,
                title = "GitHub",
                payload = byteArrayOf(),
                crdtState = byteArrayOf(),
                dateCreated = "",
                dateModified = "",
                lastBackedUpAt = null,
                identityId = UUID.randomUUID(),
            )

        composeTestRule.setContent {
            MaterialTheme {
                VaultItemRow(item = testItem, onClick = {})
            }
        }

        // Verify that the row is a single focusable node containing both texts
        // In the unmerged tree, "GitHub" and "PASSWORD" are separate.
        // In the merged tree (TalkBack's view), they are grouped into a single node.
        composeTestRule
            .onNode(hasText("GitHub").and(hasText("PASSWORD")), useUnmergedTree = false)
            .assertExists()
            .assertHasClickAction()
    }
}
