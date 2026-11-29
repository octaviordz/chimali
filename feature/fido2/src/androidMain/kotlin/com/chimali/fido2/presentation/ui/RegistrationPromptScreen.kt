package com.chimali.fido2.presentation.ui

import android.content.Context
import android.content.ContextWrapper
import androidx.biometric.BiometricPrompt
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Lock
import androidx.compose.material3.Card
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberUpdatedState
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.core.content.ContextCompat
import androidx.fragment.app.FragmentActivity
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import com.chimali.core.common.annotation.Req
import com.chimali.fido2.domain.service.VerificationMethod
import com.chimali.fido2.presentation.ui.components.ChimaliButton
import com.chimali.fido2.presentation.ui.components.ChimaliOutlinedButton
import com.chimali.fido2.presentation.viewmodel.RegistrationEffect
import com.chimali.fido2.presentation.viewmodel.RegistrationIntent
import com.chimali.fido2.presentation.viewmodel.RegistrationPromptViewModel
import com.chimali.fido2.presentation.viewmodel.RegistrationState
import kotlinx.coroutines.flow.collectLatest
import org.koin.compose.viewmodel.koinViewModel

/** Walk up the ContextWrapper chain to find the underlying FragmentActivity. */
private fun Context.findFragmentActivity(): FragmentActivity? {
    var ctx = this
    while (ctx is ContextWrapper) {
        if (ctx is FragmentActivity) return ctx
        ctx = ctx.baseContext
    }
    return null
}

/**
 * T063 — FIDO2 Registration Prompt Screen.
 *
 * Shown to the user when a website/app requests a new passkey credential.
 * Collects user consent (confirm or cancel), then delegates to biometric or PIN.
 *
 * @param onSuccess   Called with the new credential after successful registration.
 * @param onCancel    Called when user dismisses without registering.
 * @param viewModel   Hilt-injected [RegistrationPromptViewModel].
 * Also forwards biometric completion or cancellation to [viewModel].
 */
@Composable
@Req("FR-HID-030", "FR-AUTH-010")
fun RegistrationPromptScreen(
    onSuccess: (credentialId: String) -> Unit,
    onCancel: () -> Unit,
    modifier: Modifier = Modifier,
    onOpenSettings: () -> Unit = {},
    viewModel: RegistrationPromptViewModel = koinViewModel(),
) {
    val state by viewModel.state.collectAsStateWithLifecycle()

    val context = LocalContext.current
    val activity = context.findFragmentActivity()

    val updatedOnSuccess by rememberUpdatedState(onSuccess)
    val updatedOnCancel by rememberUpdatedState(onCancel)
    var activePrompt by remember { mutableStateOf<Pair<Long, BiometricPrompt>?>(null) }

    DisposableEffect(Unit) {
        onDispose {
            activePrompt?.second?.cancelAuthentication()
            activePrompt = null
        }
    }

    // Handle one-shot effects
    LaunchedEffect(Unit) {
        viewModel.effects.collectLatest { effect ->
            when (effect) {
                is RegistrationEffect.NavigateBack -> updatedOnCancel()
                is RegistrationEffect.NavigateToSuccess -> updatedOnSuccess(effect.credentialId)
                is RegistrationEffect.CancelSystemPrompt -> {
                    if (activePrompt?.first == effect.promptId) {
                        activePrompt?.second?.cancelAuthentication()
                        activePrompt = null
                    }
                }
                is RegistrationEffect.LaunchSystemPrompt -> {
                    activity?.let { act ->
                        val executor = ContextCompat.getMainExecutor(act)
                        val promptInfo =
                            BiometricPrompt.PromptInfo
                                .Builder()
                                .setTitle(effect.promptTitle)
                                .setSubtitle(effect.promptSubtitle)
                                .allowFidoUserVerification()
                                .build()

                        val biometricPrompt =
                            BiometricPrompt(
                                act,
                                executor,
                                object : BiometricPrompt.AuthenticationCallback() {
                                    override fun onAuthenticationError(
                                        errorCode: Int,
                                        errString: CharSequence,
                                    ) {
                                        super.onAuthenticationError(errorCode, errString)
                                        // Only treat cancel as an explicit failure vs error
                                        val isCancel =
                                            errorCode == BiometricPrompt.ERROR_CANCELED ||
                                                errorCode == BiometricPrompt.ERROR_USER_CANCELED
                                        if (isCancel) {
                                            if (activePrompt?.first == effect.promptId) activePrompt = null
                                            viewModel.handleIntent(
                                                RegistrationIntent.UserVerificationFailed(
                                                    effect.promptId,
                                                    "Verification cancelled by user",
                                                ),
                                            )
                                        } else {
                                            if (activePrompt?.first == effect.promptId) activePrompt = null
                                            viewModel.handleIntent(
                                                RegistrationIntent.UserVerificationFailed(
                                                    effect.promptId,
                                                    errString.toString(),
                                                ),
                                            )
                                        }
                                    }

                                    override fun onAuthenticationSucceeded(
                                        result: BiometricPrompt.AuthenticationResult,
                                    ) {
                                        super.onAuthenticationSucceeded(result)
                                        if (activePrompt?.first == effect.promptId) activePrompt = null
                                        viewModel.handleIntent(
                                            RegistrationIntent.UserVerificationSuccess(effect.promptId),
                                        )
                                    }
                                },
                            )
                        activePrompt = effect.promptId to biometricPrompt
                        biometricPrompt.authenticate(promptInfo)
                    } ?: run {
                        viewModel.handleIntent(
                            RegistrationIntent.UserVerificationFailed(
                                effect.promptId,
                                "Activity context required for biometric prompt",
                            ),
                        )
                    }
                }
                is RegistrationEffect.ShowSnackbar -> { /* handled via state */ }
            }
        }
    }

    RegistrationPromptContent(
        state = state,
        onConfirm = { viewModel.handleIntent(RegistrationIntent.ConfirmRegistration) },
        onCancel = { viewModel.handleIntent(RegistrationIntent.CancelRegistration) },
        onRetry = { viewModel.handleIntent(RegistrationIntent.Retry) },
        onOpenSettings = onOpenSettings,
        modifier = modifier,
    )
}

/** Renders [state] and invokes the supplied registration action callbacks. */
@Composable
@Req("FR-HID-030", "FR-AUTH-010")
internal fun RegistrationPromptContent(
    state: RegistrationState,
    onConfirm: () -> Unit,
    onCancel: () -> Unit,
    onRetry: () -> Unit,
    modifier: Modifier = Modifier,
    onOpenSettings: () -> Unit = {},
) {
    Surface(
        modifier = modifier.fillMaxSize(),
        color = MaterialTheme.colorScheme.background,
    ) {
        AnimatedContent(
            targetState = state,
            transitionSpec = { fadeIn() togetherWith fadeOut() },
            label = "registration-state",
        ) { currentState ->
            when (currentState) {
                is RegistrationState.Idle -> {
                    Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                        CircularProgressIndicator()
                    }
                }

                is RegistrationState.AwaitingUserConsent -> {
                    AwaitingConsentContent(
                        state = currentState,
                        onConfirm = onConfirm,
                        onCancel = onCancel,
                        onOpenSettings = onOpenSettings,
                    )
                }

                is RegistrationState.AwaitingUserVerification -> {
                    Box(
                        Modifier.fillMaxSize().semantics { contentDescription = "User verification prompt" },
                        contentAlignment = Alignment.Center,
                    ) {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(16.dp),
                        ) {
                            Icon(
                                imageVector = Icons.Filled.Lock,
                                contentDescription = "Authentication",
                                modifier = Modifier.size(72.dp),
                                tint = MaterialTheme.colorScheme.primary,
                            )
                            Text("Please verify your identity", style = MaterialTheme.typography.titleMedium)
                        }
                    }
                }

                is RegistrationState.Processing -> {
                    Box(
                        Modifier.fillMaxSize().semantics { contentDescription = "Registering credential" },
                        contentAlignment = Alignment.Center,
                    ) {
                        RegistrationProgressIndicator()
                    }
                }

                is RegistrationState.Success -> {
                    Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(16.dp),
                            modifier = Modifier.padding(32.dp).semantics { liveRegion = LiveRegionMode.Polite },
                        ) {
                            Surface(
                                shape = CircleShape,
                                color = MaterialTheme.colorScheme.primaryContainer,
                                modifier = Modifier.size(80.dp),
                            ) {
                                Box(contentAlignment = Alignment.Center) {
                                    Icon(
                                        Icons.Filled.Lock,
                                        contentDescription = null,
                                        modifier = Modifier.size(40.dp),
                                        tint = MaterialTheme.colorScheme.onPrimaryContainer,
                                    )
                                }
                            }
                            Text(
                                "Passkey created!",
                                style = MaterialTheme.typography.headlineSmall,
                                fontWeight = FontWeight.Bold,
                                modifier = Modifier.semantics { heading() },
                            )
                            Text(
                                "You can now sign in with your passkey.",
                                textAlign = TextAlign.Center,
                                color = MaterialTheme.colorScheme.onSurfaceVariant,
                            )
                        }
                    }
                }

                is RegistrationState.Error -> {
                    Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
                        Column(
                            horizontalAlignment = Alignment.CenterHorizontally,
                            verticalArrangement = Arrangement.spacedBy(16.dp),
                            modifier = Modifier.padding(32.dp).semantics { liveRegion = LiveRegionMode.Polite },
                        ) {
                            Text(
                                "Registration failed",
                                style = MaterialTheme.typography.titleLarge,
                                color = MaterialTheme.colorScheme.error,
                            )
                            Text(currentState.message, textAlign = TextAlign.Center)
                            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                                ChimaliOutlinedButton(onClick = onCancel) { Text("Cancel") }
                                if (currentState.isRetryable) {
                                    ChimaliButton(onClick = onRetry) { Text("Try again") }
                                }
                            }
                        }
                    }
                }

                is RegistrationState.Cancelled -> {
                    // Will navigate away; show nothing
                }
            }
        }
    }
}

@Composable
private fun AwaitingConsentContent(
    state: RegistrationState.AwaitingUserConsent,
    onConfirm: () -> Unit,
    onCancel: () -> Unit,
    onOpenSettings: () -> Unit,
) {
    Column(
        modifier =
            Modifier
                .fillMaxSize()
                .padding(24.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        // Shield icon
        Surface(
            shape = CircleShape,
            color = MaterialTheme.colorScheme.primaryContainer,
            modifier = Modifier.size(96.dp),
        ) {
            Box(contentAlignment = Alignment.Center) {
                Icon(
                    imageVector = Icons.Filled.Lock,
                    contentDescription = "Security",
                    modifier = Modifier.size(48.dp),
                    tint = MaterialTheme.colorScheme.onPrimaryContainer,
                )
            }
        }

        Spacer(Modifier.height(24.dp))

        Text(
            text = "Create Passkey",
            style = MaterialTheme.typography.headlineMedium,
            fontWeight = FontWeight.Bold,
            modifier = Modifier.semantics { heading() },
        )

        Spacer(Modifier.height(8.dp))

        // Site/RP card
        Card(
            modifier =
                Modifier
                    .fillMaxWidth()
                    .semantics(mergeDescendants = true) { },
            shape = RoundedCornerShape(12.dp),
        ) {
            Column(
                modifier = Modifier.padding(16.dp),
                verticalArrangement = Arrangement.spacedBy(4.dp),
            ) {
                Text(
                    text = state.rpName.toBoundaryString(),
                    style = MaterialTheme.typography.titleMedium,
                    fontWeight = FontWeight.SemiBold,
                )
                Text(
                    text = state.rpId.toBoundaryString(),
                    style = MaterialTheme.typography.bodySmall,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
        }

        Spacer(Modifier.height(8.dp))

        // User card
        Card(
            modifier =
                Modifier
                    .fillMaxWidth()
                    .semantics(mergeDescendants = true) { },
            shape = RoundedCornerShape(12.dp),
        ) {
            Column(
                modifier = Modifier.padding(16.dp),
                verticalArrangement = Arrangement.spacedBy(4.dp),
            ) {
                Text(
                    "Signing in as",
                    style = MaterialTheme.typography.labelMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
                Text(
                    text = state.userDisplayName.toBoundaryString(),
                    style = MaterialTheme.typography.bodyLarge,
                    fontWeight = FontWeight.Medium,
                )
                if (!state.userName.contentEquals(state.userDisplayName)) {
                    Text(
                        state.userName.toBoundaryString(),
                        style = MaterialTheme.typography.bodySmall,
                        color = MaterialTheme.colorScheme.onSurfaceVariant,
                    )
                }
            }
        }

        Spacer(Modifier.height(8.dp))

        // Verification method info
        if (state.availableMethod != VerificationMethod.NONE) {
            val methodLabel =
                when (state.availableMethod) {
                    VerificationMethod.BIOMETRIC -> "You'll verify with biometric"
                    VerificationMethod.PIN -> "You'll verify with your PIN"
                    else -> "Verification required"
                }
            Text(
                text = methodLabel,
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
            Spacer(Modifier.height(16.dp))
        }

        Spacer(Modifier.height(16.dp))

        // Action buttons
        ChimaliButton(
            onClick = onConfirm,
            modifier =
                Modifier
                    .fillMaxWidth()
                    .semantics { contentDescription = "Confirm registration button" },
        ) {
            Text("Create Passkey")
        }

        Spacer(Modifier.height(8.dp))

        ChimaliOutlinedButton(
            onClick = onCancel,
            modifier =
                Modifier
                    .fillMaxWidth()
                    .semantics { contentDescription = "Cancel registration button" },
        ) {
            Text("Cancel")
        }
        TextButton(
            onClick = onOpenSettings,
            modifier = Modifier.fillMaxWidth().semantics { contentDescription = "Open transport settings" },
        ) {
            Text("Transport settings")
        }
    }
}
