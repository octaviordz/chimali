package com.chimali.fido2.presentation.ui

import android.content.Context
import androidx.activity.ComponentActivity
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.compose.ui.test.junit4.v2.createAndroidComposeRule
import androidx.test.ext.junit.runners.AndroidJUnit4
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BiometricPromptComponentIdentityBoundaryDeviceTest {
    @get:Rule
    val composeRule = createAndroidComposeRule<ComponentActivity>()

    @Test
    fun promptReceivesCurrentIdentityAndCancelsWhenIdentityChangesOrComponentDisposes() {
        val launcher = RecordingBiometricPromptLauncher()
        var visible by mutableStateOf(true)
        var title by mutableStateOf(FIRST_TITLE)
        var subtitle by mutableStateOf(FIRST_SUBTITLE)

        composeRule.setContent {
            if (visible) {
                BiometricPromptComponentWithLauncher(
                    title = title,
                    subtitle = subtitle,
                    description = DESCRIPTION,
                    negativeButtonText = NEGATIVE_BUTTON,
                    onSuccess = {},
                    onError = { _, _ -> },
                    onFallback = {},
                    launcher = launcher,
                )
            }
        }

        composeRule.waitForIdle()
        assertEquals(FIRST_TITLE, launcher.requests.single().title)
        assertEquals(FIRST_SUBTITLE, launcher.requests.single().subtitle)
        assertEquals(DESCRIPTION, launcher.requests.single().description)
        assertEquals(NEGATIVE_BUTTON, launcher.requests.single().negativeButtonText)

        composeRule.runOnIdle {
            title = SECOND_TITLE
            subtitle = SECOND_SUBTITLE
        }
        composeRule.waitForIdle()

        assertEquals(2, launcher.requests.size)
        assertEquals(1, launcher.cancelCount)
        assertEquals(SECOND_TITLE, launcher.requests.last().title)
        assertEquals(SECOND_SUBTITLE, launcher.requests.last().subtitle)

        composeRule.runOnIdle { visible = false }
        composeRule.waitForIdle()

        assertEquals(2, launcher.cancelCount)
    }

    private class RecordingBiometricPromptLauncher : BiometricPromptLauncher {
        val requests = mutableListOf<BiometricPromptRequest>()
        var cancelCount = 0
            private set

        override fun launch(
            context: Context,
            request: BiometricPromptRequest,
            callbacks: BiometricPromptResultCallbacks,
        ): BiometricPromptSession {
            requests += request
            return BiometricPromptSession { cancelCount++ }
        }
    }

    private companion object {
        const val FIRST_TITLE = "Synthetic relying party one"
        const val FIRST_SUBTITLE = "Synthetic credential label one"
        const val SECOND_TITLE = "Synthetic relying party two"
        const val SECOND_SUBTITLE = "Synthetic credential label two"
        const val DESCRIPTION = "Synthetic user verification"
        const val NEGATIVE_BUTTON = "Use test fallback"
    }
}
