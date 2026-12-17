package com.chimali.fido2.presentation.ui

import android.content.Context
import android.content.ContextWrapper
import androidx.biometric.BiometricPrompt
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.core.content.ContextCompat
import androidx.fragment.app.FragmentActivity

/** Receives results for one registration prompt instance. */
internal interface RegistrationPromptResultCallbacks {
    fun onSuccess()

    fun onError(
        errorCode: Int,
        message: String,
    )
}

internal fun interface RegistrationPromptSession {
    fun cancel()
}

/** Isolates the Android prompt lifecycle so registration prompt ownership can be exercised on-device. */
internal fun interface RegistrationPromptLauncher {
    fun launch(
        context: Context,
        title: String,
        subtitle: String,
        callbacks: RegistrationPromptResultCallbacks,
    ): RegistrationPromptSession?
}

// This internal CompositionLocal is only the deterministic UI-test seam; production defaults to Android.
@Suppress("CompositionLocalAllowlist")
internal val LocalRegistrationPromptLauncher =
    staticCompositionLocalOf<RegistrationPromptLauncher> { AndroidRegistrationPromptLauncher }

internal object AndroidRegistrationPromptLauncher : RegistrationPromptLauncher {
    override fun launch(
        context: Context,
        title: String,
        subtitle: String,
        callbacks: RegistrationPromptResultCallbacks,
    ): RegistrationPromptSession? {
        val activity = context.findRegistrationFragmentActivity() ?: return null
        val promptInfo =
            BiometricPrompt.PromptInfo
                .Builder()
                .setTitle(title)
                .setSubtitle(subtitle)
                .allowFidoUserVerification()
                .build()
        val prompt =
            BiometricPrompt(
                activity,
                ContextCompat.getMainExecutor(activity),
                object : BiometricPrompt.AuthenticationCallback() {
                    override fun onAuthenticationError(
                        errorCode: Int,
                        errString: CharSequence,
                    ) {
                        super.onAuthenticationError(errorCode, errString)
                        callbacks.onError(errorCode, errString.toString())
                    }

                    override fun onAuthenticationSucceeded(result: BiometricPrompt.AuthenticationResult) {
                        super.onAuthenticationSucceeded(result)
                        callbacks.onSuccess()
                    }
                },
            )
        prompt.authenticate(promptInfo)
        return RegistrationPromptSession(prompt::cancelAuthentication)
    }
}

private fun Context.findRegistrationFragmentActivity(): FragmentActivity? {
    var current = this
    while (current is ContextWrapper) {
        if (current is FragmentActivity) return current
        current = current.baseContext
    }
    return null
}
