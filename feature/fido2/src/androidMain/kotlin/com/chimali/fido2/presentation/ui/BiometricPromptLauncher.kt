package com.chimali.fido2.presentation.ui

import android.content.Context
import androidx.biometric.BiometricManager
import androidx.biometric.BiometricPrompt
import androidx.core.content.ContextCompat
import androidx.fragment.app.FragmentActivity

/** Values sent to the Android system prompt. This type intentionally avoids a data-class `toString()`. */
internal class BiometricPromptRequest(
    val title: String,
    val subtitle: String,
    val description: String?,
    val negativeButtonText: String,
)

internal interface BiometricPromptResultCallbacks {
    fun onSuccess()

    fun onError(
        errorCode: Int,
        message: String,
    )

    fun onFallback()
}

internal fun interface BiometricPromptSession {
    fun cancel()
}

internal fun interface BiometricPromptLauncher {
    fun launch(
        context: Context,
        request: BiometricPromptRequest,
        callbacks: BiometricPromptResultCallbacks,
    ): BiometricPromptSession?
}

internal object AndroidBiometricPromptLauncher : BiometricPromptLauncher {
    override fun launch(
        context: Context,
        request: BiometricPromptRequest,
        callbacks: BiometricPromptResultCallbacks,
    ): BiometricPromptSession? {
        val activity = context as? FragmentActivity ?: return null
        val promptInfo =
            BiometricPrompt.PromptInfo
                .Builder()
                .setTitle(request.title)
                .setSubtitle(request.subtitle)
                .apply {
                    request.description?.let { setDescription(it) }
                    setNegativeButtonText(request.negativeButtonText)
                    setAllowedAuthenticators(
                        BiometricManager.Authenticators.BIOMETRIC_STRONG or
                            BiometricManager.Authenticators.BIOMETRIC_WEAK,
                    )
                }.build()
        val prompt =
            BiometricPrompt(
                activity,
                ContextCompat.getMainExecutor(context),
                object : BiometricPrompt.AuthenticationCallback() {
                    override fun onAuthenticationSucceeded(result: BiometricPrompt.AuthenticationResult) {
                        callbacks.onSuccess()
                    }

                    override fun onAuthenticationError(
                        errorCode: Int,
                        errString: CharSequence,
                    ) {
                        if (errorCode == BiometricPrompt.ERROR_NEGATIVE_BUTTON ||
                            errorCode == BiometricPrompt.ERROR_USER_CANCELED
                        ) {
                            callbacks.onFallback()
                        } else {
                            callbacks.onError(errorCode, errString.toString())
                        }
                    }

                    override fun onAuthenticationFailed() {
                        // Partial attempt — dialog remains open, no action needed.
                    }
                },
            )

        prompt.authenticate(promptInfo)
        return BiometricPromptSession(prompt::cancelAuthentication)
    }
}
