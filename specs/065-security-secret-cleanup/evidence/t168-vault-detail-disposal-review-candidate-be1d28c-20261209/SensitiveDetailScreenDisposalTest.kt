package com.chimali.feature.vault.ui

import androidx.activity.ComponentActivity
import androidx.compose.material3.MaterialTheme
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.compose.ui.test.onNodeWithContentDescription
import androidx.compose.ui.test.onNodeWithText
import androidx.compose.ui.test.performClick
import com.chimali.feature.vault.internal.payload.CreditCardPayload
import com.chimali.feature.vault.internal.payload.CustomField
import com.chimali.feature.vault.internal.payload.PasswordPayload
import com.chimali.feature.vault.internal.payload.SecureNotePayload
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test

/** Verifies the detail screens erase each payload owner when removed from composition. */
class SensitiveDetailScreenDisposalTest {
    @get:Rule
    val compose = createAndroidComposeRule<ComponentActivity>()

    @Test
    fun passwordDetailErasesAllPayloadBuffersOnDisposal() {
        val title = "synthetic-password-entry".toCharArray()
        val username = "synthetic-user".toCharArray()
        val password = "synthetic-password-value".toCharArray()
        val uri = "https://synthetic.invalid".toCharArray()
        val notes = "synthetic-password-notes".toCharArray()
        val customName = "synthetic-password-field".toCharArray()
        val customValue = "synthetic-password-custom".toCharArray()
        val payload =
            PasswordPayload(
                title,
                username,
                password,
                uri,
                notes,
                listOf(CustomField(customName, customValue, isConcealed = false)),
            )
        val visible = mutableStateOf(true)

        compose.setContent {
            MaterialTheme {
                if (visible.value) {
                    PasswordDetailScreen(payload, onEdit = {}, onDelete = {}, onBack = {})
                }
            }
        }
        compose.onNodeWithContentDescription("Show password").performClick()
        compose.onNodeWithText("synthetic-password-value").assertExists()

        compose.runOnIdle { visible.value = false }
        val buffers = listOf(title, username, password, uri, notes, customName, customValue)
        compose.waitUntil(timeoutMillis = 5_000) { buffers.all(::isErased) }
        assertTrue("Password payload and custom-field buffers must be overwritten", buffers.all(::isErased))
    }

    @Test
    fun passwordDetailErasesReplacedPayloadWithoutErasingReplacement() {
        val oldBuffers = passwordBuffers("old")
        val newBuffers = passwordBuffers("new")
        val payload = mutableStateOf(oldBuffers.payload)
        val visible = mutableStateOf(true)

        compose.setContent {
            MaterialTheme {
                if (visible.value) {
                    PasswordDetailScreen(payload.value, onEdit = {}, onDelete = {}, onBack = {})
                }
            }
        }

        compose.runOnIdle { payload.value = newBuffers.payload }
        compose.waitUntil(timeoutMillis = 5_000) { oldBuffers.all(::isErased) }
        assertTrue("Replacing a password payload must erase its old buffers", oldBuffers.all(::isErased))
        assertTrue("The replacement remains owned by the visible screen", newBuffers.all { !isErased(it) })

        compose.runOnIdle { visible.value = false }
        compose.waitUntil(timeoutMillis = 5_000) { newBuffers.all(::isErased) }
        assertTrue("Disposal must then erase the replacement buffers", newBuffers.all(::isErased))
    }

    @Test
    fun creditCardDetailErasesAllPayloadBuffersOnDisposal() {
        val title = "synthetic-card-entry".toCharArray()
        val cardholder = "synthetic-cardholder".toCharArray()
        val number = "4111111111111111".toCharArray()
        val expiration = "12/29".toCharArray()
        val cvv = "987".toCharArray()
        val notes = "synthetic-card-notes".toCharArray()
        val customName = "synthetic-card-field".toCharArray()
        val customValue = "synthetic-card-custom".toCharArray()
        val payload =
            CreditCardPayload(
                title,
                cardholder,
                number,
                expiration,
                cvv,
                notes,
                listOf(CustomField(customName, customValue, isConcealed = false)),
            )
        val visible = mutableStateOf(true)

        compose.setContent {
            MaterialTheme {
                if (visible.value) {
                    CreditCardDetailScreen(payload, onEdit = {}, onDelete = {}, onBack = {})
                }
            }
        }
        compose.onNodeWithContentDescription("Show card number").performClick()
        compose.onNodeWithContentDescription("Show CVV").performClick()
        compose.onNodeWithText("4111 1111 1111 1111").assertExists()
        compose.onNodeWithText("987").assertExists()

        compose.runOnIdle { visible.value = false }
        val buffers = listOf(title, cardholder, number, expiration, cvv, notes, customName, customValue)
        compose.waitUntil(timeoutMillis = 5_000) { buffers.all(::isErased) }
        assertTrue("Credit-card payload and custom-field buffers must be overwritten", buffers.all(::isErased))
    }

    @Test
    fun creditCardDetailErasesReplacedPayloadWithoutErasingReplacement() {
        val oldBuffers = creditCardBuffers("old")
        val newBuffers = creditCardBuffers("new")
        val payload = mutableStateOf(oldBuffers.payload)
        val visible = mutableStateOf(true)

        compose.setContent {
            MaterialTheme {
                if (visible.value) {
                    CreditCardDetailScreen(payload.value, onEdit = {}, onDelete = {}, onBack = {})
                }
            }
        }

        compose.runOnIdle { payload.value = newBuffers.payload }
        compose.waitUntil(timeoutMillis = 5_000) { oldBuffers.all(::isErased) }
        assertTrue("Replacing a card payload must erase its old buffers", oldBuffers.all(::isErased))
        assertTrue("The replacement remains owned by the visible screen", newBuffers.all { !isErased(it) })

        compose.runOnIdle { visible.value = false }
        compose.waitUntil(timeoutMillis = 5_000) { newBuffers.all(::isErased) }
        assertTrue("Disposal must then erase the replacement buffers", newBuffers.all(::isErased))
    }

    @Test
    fun secureNoteDetailErasesAllPayloadBuffersOnDisposal() {
        val title = "synthetic-note-entry".toCharArray()
        val content = "synthetic-secure-note-body".toCharArray()
        val customName = "synthetic-note-field".toCharArray()
        val customValue = "synthetic-note-custom".toCharArray()
        val payload =
            SecureNotePayload(
                title,
                content,
                listOf(CustomField(customName, customValue, isConcealed = false)),
            )
        val visible = mutableStateOf(true)

        compose.setContent {
            MaterialTheme {
                if (visible.value) {
                    SecureNoteDetailScreen(payload, onEdit = {}, onDelete = {}, onBack = {})
                }
            }
        }
        compose.onNodeWithText("synthetic-secure-note-body").assertExists()

        compose.runOnIdle { visible.value = false }
        val buffers = listOf(title, content, customName, customValue)
        compose.waitUntil(timeoutMillis = 5_000) { buffers.all(::isErased) }
        assertTrue("Secure-note payload and custom-field buffers must be overwritten", buffers.all(::isErased))
    }

    @Test
    fun secureNoteDetailErasesReplacedPayloadWithoutErasingReplacement() {
        val oldBuffers = secureNoteBuffers("old")
        val newBuffers = secureNoteBuffers("new")
        val payload = mutableStateOf(oldBuffers.payload)
        val visible = mutableStateOf(true)

        compose.setContent {
            MaterialTheme {
                if (visible.value) {
                    SecureNoteDetailScreen(payload.value, onEdit = {}, onDelete = {}, onBack = {})
                }
            }
        }

        compose.runOnIdle { payload.value = newBuffers.payload }
        compose.waitUntil(timeoutMillis = 5_000) { oldBuffers.all(::isErased) }
        assertTrue("Replacing a note payload must erase its old buffers", oldBuffers.all(::isErased))
        assertTrue("The replacement remains owned by the visible screen", newBuffers.all { !isErased(it) })

        compose.runOnIdle { visible.value = false }
        compose.waitUntil(timeoutMillis = 5_000) { newBuffers.all(::isErased) }
        assertTrue("Disposal must then erase the replacement buffers", newBuffers.all(::isErased))
    }

    private fun isErased(buffer: CharArray): Boolean = buffer.all { it == '\u0000' }

    private fun passwordBuffers(prefix: String): PasswordBuffers {
        val title = "$prefix-title".toCharArray()
        val username = "$prefix-user".toCharArray()
        val password = "$prefix-password".toCharArray()
        val uri = "https://$prefix.invalid".toCharArray()
        val notes = "$prefix-notes".toCharArray()
        val customName = "$prefix-custom-name".toCharArray()
        val customValue = "$prefix-custom-value".toCharArray()
        return PasswordBuffers(
            PasswordPayload(
                title,
                username,
                password,
                uri,
                notes,
                listOf(CustomField(customName, customValue, isConcealed = false)),
            ),
            listOf(title, username, password, uri, notes, customName, customValue),
        )
    }

    private fun creditCardBuffers(prefix: String): CreditCardBuffers {
        val title = "$prefix-card-title".toCharArray()
        val cardholder = "$prefix-cardholder".toCharArray()
        val number = "4111111111111111".toCharArray()
        val expiration = "12/29".toCharArray()
        val cvv = "987".toCharArray()
        val notes = "$prefix-card-notes".toCharArray()
        val customName = "$prefix-card-custom-name".toCharArray()
        val customValue = "$prefix-card-custom-value".toCharArray()
        return CreditCardBuffers(
            CreditCardPayload(
                title,
                cardholder,
                number,
                expiration,
                cvv,
                notes,
                listOf(CustomField(customName, customValue, isConcealed = false)),
            ),
            listOf(title, cardholder, number, expiration, cvv, notes, customName, customValue),
        )
    }

    private fun secureNoteBuffers(prefix: String): SecureNoteBuffers {
        val title = "$prefix-note-title".toCharArray()
        val content = "$prefix-note-content".toCharArray()
        val customName = "$prefix-note-custom-name".toCharArray()
        val customValue = "$prefix-note-custom-value".toCharArray()
        return SecureNoteBuffers(
            SecureNotePayload(
                title,
                content,
                listOf(CustomField(customName, customValue, isConcealed = false)),
            ),
            listOf(title, content, customName, customValue),
        )
    }

    private data class PasswordBuffers(
        val payload: PasswordPayload,
        val buffers: List<CharArray>,
    ) : List<CharArray> by buffers

    private data class CreditCardBuffers(
        val payload: CreditCardPayload,
        val buffers: List<CharArray>,
    ) : List<CharArray> by buffers

    private data class SecureNoteBuffers(
        val payload: SecureNotePayload,
        val buffers: List<CharArray>,
    ) : List<CharArray> by buffers
}
