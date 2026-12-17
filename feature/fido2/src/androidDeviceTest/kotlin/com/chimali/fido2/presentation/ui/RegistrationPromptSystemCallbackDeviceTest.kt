package com.chimali.fido2.presentation.ui

import android.content.Context
import androidx.activity.ComponentActivity
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.test.ext.junit.runners.AndroidJUnit4
import com.chimali.fido2.presentation.viewmodel.RegistrationEffect
import com.chimali.fido2.presentation.viewmodel.RegistrationIntent
import com.chimali.fido2.presentation.viewmodel.RegistrationPromptViewModel
import com.chimali.fido2.presentation.viewmodel.RegistrationState
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.receiveAsFlow
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

private const val FIRST_PROMPT_ID = 11L
private const val REPLACEMENT_PROMPT_ID = 12L

@RunWith(AndroidJUnit4::class)
class RegistrationPromptSystemCallbackDeviceTest {
    @get:Rule
    val composeRule = createAndroidComposeRule<ComponentActivity>()

    @Test
    fun delayedCallbackFromCancelledPromptKeepsReplacementPromptOwnedAndCarriesOldId() {
        val effects = Channel<RegistrationEffect>(Channel.BUFFERED)
        val state = MutableStateFlow<RegistrationState>(RegistrationState.Idle)
        val viewModel = mockk<RegistrationPromptViewModel>(relaxed = true)
        every { viewModel.effects } returns effects.receiveAsFlow()
        every { viewModel.state } returns state
        val launcher = RecordingRegistrationPromptLauncher()
        var visible by mutableStateOf(true)

        composeRule.setContent {
            if (visible) {
                CompositionLocalProvider(LocalRegistrationPromptLauncher provides launcher) {
                    RegistrationPromptScreen(
                        onSuccess = {},
                        onCancel = {},
                        viewModel = viewModel,
                    )
                }
            }
        }
        composeRule.waitForIdle()

        assertTrue(
            effects.trySend(RegistrationEffect.LaunchSystemPrompt(FIRST_PROMPT_ID, "RP one", "User one")).isSuccess,
        )
        composeRule.waitForIdle()
        val cancelledPrompt = launcher.sessions.single()

        assertTrue(effects.trySend(RegistrationEffect.CancelSystemPrompt(FIRST_PROMPT_ID)).isSuccess)
        composeRule.waitForIdle()
        assertEquals(1, cancelledPrompt.cancelCount)

        assertTrue(
            effects
                .trySend(
                    RegistrationEffect.LaunchSystemPrompt(REPLACEMENT_PROMPT_ID, "RP two", "User two"),
                ).isSuccess,
        )
        composeRule.waitForIdle()
        val replacementPrompt = launcher.sessions.last()

        // A delayed success from the cancelled UI session must retain its original prompt ID
        // and must not clear or cancel the currently active replacement session.
        composeRule.runOnIdle { cancelledPrompt.callbacks.onSuccess() }
        composeRule.waitForIdle()
        verify(exactly = 1) { viewModel.handleIntent(RegistrationIntent.UserVerificationSuccess(FIRST_PROMPT_ID)) }
        assertEquals(0, replacementPrompt.cancelCount)

        // Disposing the screen must still cancel the replacement prompt after the stale
        // callback, even though that callback was delivered by the prior session.
        composeRule.runOnIdle { visible = false }
        composeRule.waitForIdle()
        assertEquals(1, replacementPrompt.cancelCount)
        assertFalse(visible)
    }

    private class RecordingRegistrationPromptLauncher : RegistrationPromptLauncher {
        val sessions = mutableListOf<RecordingSession>()

        override fun launch(
            context: Context,
            title: String,
            subtitle: String,
            callbacks: RegistrationPromptResultCallbacks,
        ): RegistrationPromptSession = RecordingSession(title, subtitle, callbacks).also(sessions::add)
    }

    private class RecordingSession(
        val title: String,
        val subtitle: String,
        val callbacks: RegistrationPromptResultCallbacks,
    ) : RegistrationPromptSession {
        var cancelCount = 0
            private set

        override fun cancel() {
            cancelCount += 1
        }
    }
}
