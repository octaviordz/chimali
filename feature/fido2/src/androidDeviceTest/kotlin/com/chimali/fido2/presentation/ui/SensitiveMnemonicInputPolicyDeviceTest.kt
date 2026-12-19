package com.chimali.fido2.presentation.ui

import android.app.KeyguardManager
import android.view.View
import android.view.ViewGroup
import android.view.inputmethod.EditorInfo
import androidx.activity.ComponentActivity
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.ui.platform.AbstractComposeView
import androidx.compose.ui.test.hasSetTextAction
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.performTextReplacement
import androidx.core.view.inputmethod.EditorInfoCompat
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assume.assumeFalse
import org.junit.Rule
import org.junit.Test

/** Checks metadata at the Compose-to-Android input boundary; it does not assess third-party IME behavior. */
class SensitiveMnemonicInputPolicyDeviceTest {
    private companion object {
        const val SURROUNDING_TEXT_LENGTH = 100
    }

    private var contentInstalled = false
    private var compositionDisposed = false
    private var previousAutofillImportance = View.IMPORTANT_FOR_AUTOFILL_AUTO

    @get:Rule
    val compose = createAndroidComposeRule<ComponentActivity>()

    @After
    @Suppress("TooGenericExceptionCaught") // Cleanup must attempt disposal after assertion or framework failures.
    fun clearSyntheticInputAndRestoreAutofillState() {
        if (!contentInstalled) return

        var cleanupFailure: Throwable? = null

        fun recordFailure(failure: Throwable) {
            val firstFailure = cleanupFailure
            if (firstFailure == null) {
                cleanupFailure = failure
            } else {
                firstFailure.addSuppressed(failure)
            }
        }

        if (!compositionDisposed) {
            try {
                val editableFields = compose.onAllNodes(hasSetTextAction())
                val fieldCount = editableFields.fetchSemanticsNodes().size
                repeat(fieldCount) { index ->
                    editableFields[index].performTextReplacement("")
                }
            } catch (failure: Throwable) {
                recordFailure(failure)
            }

            try {
                compose.runOnUiThread {
                    val contentRoot = compose.activity.findViewById<ViewGroup>(android.R.id.content)
                    val composeView = contentRoot?.getChildAt(0) as? AbstractComposeView
                    checkNotNull(composeView) { "Synthetic editor ComposeView was not attached to the activity." }
                    composeView.disposeComposition()
                    compositionDisposed = true
                }
            } catch (failure: Throwable) {
                recordFailure(failure)
            }
        }

        cleanupFailure?.let { throw it }
    }

    @Test
    fun editorMetadataIsRestrictedAndAutofillImportanceIsRestoredOnDisposal() {
        val keyguardManager = requireNotNull(compose.activity.getSystemService(KeyguardManager::class.java))
        assumeFalse(
            "This Compose boundary test requires an unlocked, interactive device",
            keyguardManager.isKeyguardLocked,
        )

        compose.runOnUiThread {
            previousAutofillImportance = compose.activity.window.decorView.importantForAutofill
        }
        val mnemonic = androidx.compose.runtime.mutableStateOf("")
        compose.setContent {
            SensitiveMnemonicInputPolicy {
                BasicTextField(value = mnemonic.value, onValueChange = { mnemonic.value = it })
            }
        }
        contentInstalled = true

        val editor = compose.onNode(hasSetTextAction())
        editor.performTextReplacement("synthetic-mnemonic-words")
        editor.performClick()
        compose.runOnIdle {
            val root = compose.activity.window.decorView.rootView
            assertEquals(View.IMPORTANT_FOR_AUTOFILL_NO_EXCLUDE_DESCENDANTS, root.importantForAutofill)

            val info = EditorInfo()
            val connection = compose.activity.currentFocus?.onCreateInputConnection(info)
            assertNotNull("Editor must expose its configured Android input connection", connection)

            val requiredFlags =
                EditorInfo.IME_FLAG_NO_PERSONALIZED_LEARNING or
                    EditorInfo.IME_FLAG_NO_EXTRACT_UI or
                    EditorInfo.IME_FLAG_NO_FULLSCREEN
            assertEquals(requiredFlags, info.imeOptions and requiredFlags)
            assertEquals(0, info.inputType and android.text.InputType.TYPE_TEXT_FLAG_AUTO_CORRECT)
            assertEquals(0, info.inputType and android.text.InputType.TYPE_TEXT_FLAG_AUTO_COMPLETE)
            assertTrueNoSuggestions(info.inputType)
            assertEquals(
                "",
                EditorInfoCompat.getInitialTextBeforeCursor(info, SURROUNDING_TEXT_LENGTH, 0)?.toString().orEmpty(),
            )
            assertEquals(
                "",
                EditorInfoCompat.getInitialTextAfterCursor(info, SURROUNDING_TEXT_LENGTH, 0)?.toString().orEmpty(),
            )
        }

        editor.performTextReplacement("")
        compose.runOnUiThread {
            val contentRoot = compose.activity.findViewById<ViewGroup>(android.R.id.content)
            val composeView = contentRoot?.getChildAt(0) as? AbstractComposeView
            checkNotNull(composeView) { "Synthetic editor ComposeView was not attached to the activity." }
            composeView.disposeComposition()
            compositionDisposed = true
            assertEquals(previousAutofillImportance, compose.activity.window.decorView.rootView.importantForAutofill)
        }
    }

    private fun assertTrueNoSuggestions(inputType: Int) {
        org.junit.Assert.assertTrue(
            inputType and android.text.InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS != 0,
        )
    }
}
