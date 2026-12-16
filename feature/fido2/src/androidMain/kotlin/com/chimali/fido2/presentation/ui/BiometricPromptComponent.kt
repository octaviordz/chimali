package com.chimali.fido2.presentation.ui

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Face
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp

/**
 * T064 — Biometric Prompt Compose component.
 *
 * Wraps Android's [BiometricPrompt] (from `androidx.biometric`) and exposes it as
 * a Compose-friendly composable. Shows a system biometric dialog (fingerprint/face/iris)
 * and surfaces the result via callbacks.
 *
 * @param title         Title shown in the biometric dialog (e.g. "Sign in with passkey").
 * @param subtitle      Subtitle, typically the RP name.
 * @param description   Optional longer description.
 * @param negativeButtonText Text of the "use password" fallback button.
 * @param onSuccess     Called when biometric authentication succeeds.
 * @param onError       Called on permanent failure (too many attempts, locked out, etc.).
 * @param onFallback    Called when the user taps the negative/fallback button.
 */
@Composable
fun BiometricPromptComponent(
    title: String,
    subtitle: String,
    onSuccess: () -> Unit,
    onError: (errorCode: Int, message: String) -> Unit,
    onFallback: () -> Unit,
    modifier: Modifier = Modifier,
    description: String? = null,
    negativeButtonText: String = "Use PIN instead",
) {
    BiometricPromptComponentWithLauncher(
        title = title,
        subtitle = subtitle,
        onSuccess = onSuccess,
        onError = onError,
        onFallback = onFallback,
        modifier = modifier,
        description = description,
        negativeButtonText = negativeButtonText,
        launcher = AndroidBiometricPromptLauncher,
    )
}

@Composable
internal fun BiometricPromptComponentWithLauncher(
    title: String,
    subtitle: String,
    onSuccess: () -> Unit,
    onError: (errorCode: Int, message: String) -> Unit,
    onFallback: () -> Unit,
    launcher: BiometricPromptLauncher,
    modifier: Modifier = Modifier,
    description: String? = null,
    negativeButtonText: String = "Use PIN instead",
) {
    val context = LocalContext.current

    val updatedOnSuccess by rememberUpdatedState(onSuccess)
    val updatedOnError by rememberUpdatedState(onError)
    val updatedOnFallback by rememberUpdatedState(onFallback)

    // Display the Android system biometric dialog when this composable enters composition.
    // Include every displayed prompt field in the key so identity or fallback text changes restart it.
    DisposableEffect(launcher, title, subtitle, description, negativeButtonText) {
        val request = BiometricPromptRequest(title, subtitle, description, negativeButtonText)
        val callbacks =
            object : BiometricPromptResultCallbacks {
                override fun onSuccess() = updatedOnSuccess()

                override fun onError(
                    errorCode: Int,
                    message: String,
                ) = updatedOnError(errorCode, message)

                override fun onFallback() = updatedOnFallback()
            }
        val session = launcher.launch(context, request, callbacks)
        onDispose {
            session?.cancel()
        }
    }

    // Visual affordance while system dialog is being shown
    Box(
        modifier =
            modifier
                .fillMaxSize()
                .semantics { contentDescription = "Biometric authentication prompt" },
        contentAlignment = Alignment.Center,
    ) {
        Column(
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.spacedBy(16.dp),
            modifier = Modifier.padding(32.dp),
        ) {
            Surface(
                shape = CircleShape,
                color = MaterialTheme.colorScheme.primaryContainer,
                modifier = Modifier.size(96.dp),
            ) {
                Box(contentAlignment = Alignment.Center) {
                    Icon(
                        imageVector = Icons.Filled.Face,
                        contentDescription = "Fingerprint icon",
                        modifier = Modifier.size(56.dp),
                        tint = MaterialTheme.colorScheme.onPrimaryContainer,
                    )
                }
            }

            Text(
                text = title,
                style = MaterialTheme.typography.titleLarge,
                fontWeight = FontWeight.Bold,
                textAlign = TextAlign.Center,
            )

            Text(
                text = subtitle,
                style = MaterialTheme.typography.bodyMedium,
                textAlign = TextAlign.Center,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )

            description?.let {
                Text(
                    text = it,
                    style = MaterialTheme.typography.bodySmall,
                    textAlign = TextAlign.Center,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }

            Spacer(Modifier.height(8.dp))

            TextButton(onClick = onFallback) {
                Text(negativeButtonText)
            }
        }
    }
}
