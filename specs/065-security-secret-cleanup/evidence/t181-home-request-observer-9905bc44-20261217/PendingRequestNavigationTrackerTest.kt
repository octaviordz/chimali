package com.chimali.fido2.presentation.navigation

import kotlin.test.Test
import kotlin.test.assertFalse
import kotlin.test.assertTrue
import kotlinx.coroutines.CompletableDeferred

class PendingRequestNavigationTrackerTest {
    @Test
    fun `same pending registration is claimed once across lifecycle redelivery`() {
        val tracker = PendingRequestNavigationTracker()
        val registration = CompletableDeferred<Unit>()

        assertTrue(tracker.claimRegistration(registration))
        assertFalse(tracker.claimRegistration(registration))

        registration.complete(Unit)
        assertFalse(tracker.claimRegistration(registration))
        assertTrue(tracker.claimRegistration(CompletableDeferred<Unit>()))
    }

    @Test
    fun `authentication remains unclaimed while registration is pending`() {
        val tracker = PendingRequestNavigationTracker()
        val registration = CompletableDeferred<Unit>()
        val authentication = CompletableDeferred<Unit>()

        assertTrue(tracker.claimRegistration(registration))
        assertFalse(tracker.claimAuthentication(authentication, registrationPending = true))

        registration.complete(Unit)
        assertTrue(tracker.claimAuthentication(authentication, registrationPending = false))
        assertFalse(tracker.claimAuthentication(authentication, registrationPending = false))
    }

    @Test
    fun `obsolete completion cannot release a replacement request claim`() {
        val tracker = PendingRequestNavigationTracker()
        val original = CompletableDeferred<Unit>()
        val replacement = CompletableDeferred<Unit>()

        assertTrue(tracker.claimRegistration(original))
        assertTrue(tracker.claimRegistration(replacement))

        original.complete(Unit)
        assertFalse(tracker.claimRegistration(replacement))

        replacement.complete(Unit)
        assertFalse(tracker.claimRegistration(replacement))
        assertTrue(tracker.claimRegistration(CompletableDeferred<Unit>()))
    }

    @Test
    fun `expired request cannot acquire a navigation claim`() {
        val tracker = PendingRequestNavigationTracker()
        val expired = CompletableDeferred<Unit>().also { it.cancel() }

        assertFalse(tracker.claimRegistration(expired))
        assertFalse(tracker.claimAuthentication(expired, registrationPending = false))
    }
}
