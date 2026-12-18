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
import java.util.concurrent.CopyOnWriteArrayList
import java.util.concurrent.atomic.AtomicInteger
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.ExperimentalForInheritanceCoroutinesApi
import kotlinx.coroutines.InternalCoroutinesApi
import kotlinx.coroutines.flow.FlowCollector
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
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
        val tracker = PendingRequestNavigationTracker()
        val registrationDeferred = CompletableDeferred<Outcome<MakeCredentialResult, DomainError>>()
        val authenticationDeferred = CompletableDeferred<Outcome<AssertionObject, DomainError>>()
        val registration = registrationRequest(registrationDeferred)
        val authentication = authenticationRequest(authenticationDeferred)
        val registrations = AtomicInteger()
        val authentications = AtomicInteger()
        val registrationSource = MutableStateFlow<Fido2UiEvent.RegistrationRequested?>(registration)
        val authenticationSource = MutableStateFlow<Fido2UiEvent.AuthenticationRequested?>(authentication)
        val pendingRegistration = ObservedStateFlow(registrationSource)
        val pendingAuthentication = ObservedStateFlow(authenticationSource)

        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.setContent {
            CompositionLocalProvider(LocalLifecycleOwner provides lifecycleOwner) {
                Fido2EventObserver(
                    pendingRegistration = pendingRegistration,
                    pendingAuthentication = pendingAuthentication,
                    navigationTracker = tracker,
                    onRegisterRequest = { registrations.incrementAndGet() },
                    onAuthenticateRequest = { authentications.incrementAndGet() },
                )
            }
        }

        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            registrations.get() == 1 &&
                pendingRegistration.emittedValues.get() >= 1 &&
                pendingAuthentication.emittedValues.get() >= 1
        }
        composeRule.waitForIdle()
        assertEquals(0, authentications.get())

        val registrationEmissionsBeforeStop = pendingRegistration.emittedValues.get()
        val authenticationEmissionsBeforeStop = pendingAuthentication.emittedValues.get()
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            pendingRegistration.activeCollectors.get() == 0 && pendingAuthentication.activeCollectors.get() == 0
        }
        assertEquals(1, registrations.get())

        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            pendingRegistration.activeCollectors.get() == 1 &&
                pendingAuthentication.activeCollectors.get() == 1 &&
                pendingRegistration.emittedValues.get() > registrationEmissionsBeforeStop &&
                pendingAuthentication.emittedValues.get() > authenticationEmissionsBeforeStop
        }
        composeRule.waitForIdle()
        assertEquals(1, registrations.get())
        assertEquals(0, authentications.get())

        assertTrue(
            "registration request should complete normally",
            registrationDeferred.complete(Outcome.Success(mockk(relaxed = true))),
        )
        composeRule.runOnIdle { registrationSource.value = null }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { authentications.get() == 1 }
        assertTrue(
            "authentication request should complete normally",
            authenticationDeferred.complete(Outcome.Success(mockk(relaxed = true))),
        )

        val authenticationEmissionsBeforeCompletedReplay = pendingAuthentication.emittedValues.get()
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            pendingRegistration.activeCollectors.get() == 0 && pendingAuthentication.activeCollectors.get() == 0
        }
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            pendingAuthentication.emittedValues.get() > authenticationEmissionsBeforeCompletedReplay
        }
        composeRule.waitForIdle()
        assertEquals("completed authentication must not navigate again on replay", 1, authentications.get())
    }

    @Test
    @Req("FR-002", "FR-004", "FR-010", "NFR-SEC-041", "TR-AUTH-031")
    fun replacementRequestRemainsClaimedWhenOldRequestCompletesAfterResume() {
        val lifecycleOwner = TestLifecycleOwner()
        val tracker = PendingRequestNavigationTracker()
        val originalDeferred = CompletableDeferred<Outcome<MakeCredentialResult, DomainError>>()
        val replacementDeferred = CompletableDeferred<Outcome<MakeCredentialResult, DomainError>>()
        val registrations = AtomicInteger()
        val claimedHandles = CopyOnWriteArrayList<CompletableDeferred<*>>()
        val registrationSource =
            MutableStateFlow<Fido2UiEvent.RegistrationRequested?>(registrationRequest(originalDeferred))
        val pendingRegistration = ObservedStateFlow(registrationSource)
        val pendingAuthentication = ObservedStateFlow(MutableStateFlow<Fido2UiEvent.AuthenticationRequested?>(null))

        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.setContent {
            CompositionLocalProvider(LocalLifecycleOwner provides lifecycleOwner) {
                Fido2EventObserver(
                    pendingRegistration = pendingRegistration,
                    pendingAuthentication = pendingAuthentication,
                    navigationTracker = tracker,
                    onRegisterRequest = {
                        registrations.incrementAndGet()
                        claimedHandles.add(registrationSource.value!!.deferred)
                    },
                    onAuthenticateRequest = {},
                )
            }
        }

        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            registrations.get() == 1 && pendingRegistration.emittedValues.get() >= 1
        }
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { pendingRegistration.activeCollectors.get() == 0 }
        val emissionsBeforeReplacementReplay = pendingRegistration.emittedValues.get()
        composeRule.runOnIdle {
            registrationSource.value = registrationRequest(replacementDeferred)
            lifecycleOwner.registry.currentState = Lifecycle.State.STARTED
        }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            registrations.get() == 2 && pendingRegistration.emittedValues.get() > emissionsBeforeReplacementReplay
        }
        composeRule.waitForIdle()
        assertSame(originalDeferred, claimedHandles[0])
        assertSame(replacementDeferred, claimedHandles[1])

        assertTrue(
            "original registration request should complete normally",
            originalDeferred.complete(Outcome.Success(mockk(relaxed = true))),
        )
        assertTrue(replacementDeferred.isActive)
        assertFalse(
            "old completion must preserve the replacement claim",
            tracker.claimRegistration(replacementDeferred),
        )
        val emissionsBeforeReplacementReplayCheck = pendingRegistration.emittedValues.get()
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { pendingRegistration.activeCollectors.get() == 0 }
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            pendingRegistration.emittedValues.get() > emissionsBeforeReplacementReplayCheck
        }
        composeRule.waitForIdle()
        assertEquals("old completion must not release the replacement claim", 2, registrations.get())
        assertSame(replacementDeferred, claimedHandles.last())

        assertTrue(
            "replacement registration request should complete normally",
            replacementDeferred.complete(Outcome.Success(mockk(relaxed = true))),
        )
        val emissionsBeforeCompletedReplay = pendingRegistration.emittedValues.get()
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.CREATED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) { pendingRegistration.activeCollectors.get() == 0 }
        composeRule.runOnIdle { lifecycleOwner.registry.currentState = Lifecycle.State.STARTED }
        composeRule.waitUntil(OBSERVER_TIMEOUT_MS) {
            pendingRegistration.emittedValues.get() > emissionsBeforeCompletedReplay
        }
        composeRule.waitForIdle()
        assertEquals("completed replacement must not navigate again on replay", 2, registrations.get())
        assertFalse(replacementDeferred.isActive)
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

    @OptIn(
        ExperimentalCoroutinesApi::class,
        ExperimentalForInheritanceCoroutinesApi::class,
        InternalCoroutinesApi::class,
    )
    private class ObservedStateFlow<T>(
        private val delegate: StateFlow<T>,
    ) : StateFlow<T> by delegate {
        val activeCollectors = AtomicInteger()
        val emittedValues = AtomicInteger()

        override suspend fun collect(collector: FlowCollector<T>): Nothing {
            activeCollectors.incrementAndGet()
            try {
                delegate.collect { value ->
                    collector.emit(value)
                    emittedValues.incrementAndGet()
                }
            } finally {
                activeCollectors.decrementAndGet()
            }
            error("StateFlow collector completed unexpectedly")
        }
    }
}
