package com.chimali.fido2.presentation.ui

import androidx.activity.ComponentActivity
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.ui.test.junit4.createAndroidComposeRule
import androidx.lifecycle.Lifecycle
import androidx.lifecycle.LifecycleOwner
import androidx.lifecycle.LifecycleRegistry
import androidx.lifecycle.compose.LocalLifecycleOwner
import com.chimali.core.common.annotation.Req
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.fido2.domain.model.AssertionObject
import com.chimali.fido2.domain.model.GetAssertionOptions
import com.chimali.fido2.domain.model.MakeCredentialOptions
import com.chimali.fido2.domain.model.MakeCredentialResult
import com.chimali.fido2.presentation.navigation.Fido2UiEvent
import com.chimali.fido2.presentation.navigation.PendingRequestNavigationTracker
import io.mockk.mockk
import java.util.concurrent.atomic.AtomicInteger
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.flow.MutableStateFlow
import org.junit.Assert.assertEquals
import org.junit.Rule
import org.junit.Test

private const val OBSERVER_TIMEOUT_MS = 5_000L
private typealias RegistrationDeferred = CompletableDeferred<Outcome<MakeCredentialResult, DomainError>>
private typealias AuthenticationDeferred = CompletableDeferred<Outcome<AssertionObject, DomainError>>

class Fido2HomeEventObserverLifecycleTest {
    @get:Rule
    val composeRule = createAndroidComposeRule<ComponentActivity>()

    @Test
    @Req("FR-002", "FR-004", "FR-010", "NFR-SEC-041", "TR-AUTH-031")
    fun concurrentRequestsKeepRegistrationPriorityAndNavigateOnceAcrossStopResume() {
        val lifecycleOwner = TestLifecycleOwner()
        val registrationDeferred =
            CompletableDeferred<Outcome<MakeCredentialResult, DomainError>>()
        val authenticationDeferred =
            CompletableDeferred<Outcome<AssertionObject, DomainError>>()
        val registration = registrationRequest(registrationDeferred)
        val authentication = authenticationRequest(authenticationDeferred)
        val registrations = AtomicInteger()
        val authentications = AtomicInteger()
        val pendingRegistration = MutableStateFlow<Fido2UiEvent.RegistrationRequested?>(registration)
        val pendingAuthentication = MutableStateFlow<Fido2UiEvent.AuthenticationRequested?>(authentication)

        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.setContent {
            CompositionLocalProvider(LocalLifecycleOwner provides lifecycleOwner) {
                Fido2EventObserver(
                    pendingRegistration = pendingRegistration,
                    pendingAuthentication = pendingAuthentication,
                    navigationTracker = PendingRequestNavigationTracker(),
                    onRegisterRequest = { registrations.incrementAndGet() },
                    onAuthenticateRequest = { authentications.incrementAndGet() },
                )
            }
        }

        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { registrations.get() == 1 }
        assertEquals(0, authentications.get())

        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitForIdle()
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { registrations.get() >= 1 }
        assertEquals(1, registrations.get())
        assertEquals(0, authentications.get())

        registrationDeferred.cancel()
        composeRule.runOnIdle { pendingRegistration.value = null }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { authentications.get() == 1 }

        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitForIdle()
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.waitForIdle()
        assertEquals(1, registrations.get())
        assertEquals(1, authentications.get())
        authenticationDeferred.cancel()
    }

    @Test
    @Req("FR-002", "FR-004", "FR-010", "NFR-SEC-041", "TR-AUTH-031")
    fun replacementRequestRemainsClaimedWhenOldRequestCompletesAfterResume() {
        val lifecycleOwner = TestLifecycleOwner()
        val originalDeferred =
            CompletableDeferred<Outcome<MakeCredentialResult, DomainError>>()
        val replacementDeferred =
            CompletableDeferred<Outcome<MakeCredentialResult, DomainError>>()
        val registrations = AtomicInteger()
        val pendingRegistration =
            MutableStateFlow<Fido2UiEvent.RegistrationRequested?>(registrationRequest(originalDeferred))
        val pendingAuthentication = MutableStateFlow<Fido2UiEvent.AuthenticationRequested?>(null)

        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.setContent {
            CompositionLocalProvider(LocalLifecycleOwner provides lifecycleOwner) {
                Fido2EventObserver(
                    pendingRegistration = pendingRegistration,
                    pendingAuthentication = pendingAuthentication,
                    navigationTracker = PendingRequestNavigationTracker(),
                    onRegisterRequest = { registrations.incrementAndGet() },
                    onAuthenticateRequest = {},
                )
            }
        }

        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { registrations.get() == 1 }
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitForIdle()
        composeRule.runOnIdle {
            pendingRegistration.value = registrationRequest(replacementDeferred)
            lifecycleOwner.registry.currentState = Lifecycle.State.STARTED
        }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { registrations.get() == 2 }

        originalDeferred.cancel()
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitForIdle()
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.waitForIdle()
        assertEquals(2, registrations.get())
        replacementDeferred.cancel()
    }

    private fun registrationRequest(deferred: RegistrationDeferred) =
        Fido2UiEvent.RegistrationRequested(
            options = mockk<MakeCredentialOptions>(relaxed = true),
            deferred = deferred,
        )

    private fun authenticationRequest(deferred: AuthenticationDeferred) =
        Fido2UiEvent.AuthenticationRequested(
            options = mockk<GetAssertionOptions>(relaxed = true),
            deferred = deferred,
        )

    private class TestLifecycleOwner : LifecycleOwner {
        val registry = LifecycleRegistry(this)
        override val lifecycle: Lifecycle = registry
    }
}
