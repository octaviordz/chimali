package com.chimali.fido2.presentation.navigation

import kotlinx.coroutines.CompletableDeferred

/**
 * Prevents a still-pending CTAP request from navigating to the same prompt more than once when
 * the home route's lifecycle collector stops and later replays its retained StateFlow value.
 * Only completion handles are retained; request payloads remain owned by the event bus/presenter.
 */
internal class PendingRequestNavigationTracker {
    private val lock = Any()
    private var registration: CompletableDeferred<*>? = null
    private var authentication: CompletableDeferred<*>? = null

    fun claimRegistration(response: CompletableDeferred<*>): Boolean = claim(response, isRegistration = true)

    fun claimAuthentication(
        response: CompletableDeferred<*>,
        registrationPending: Boolean,
    ): Boolean =
        if (registrationPending) {
            false
        } else {
            claim(response, isRegistration = false)
        }

    private fun claim(
        response: CompletableDeferred<*>,
        isRegistration: Boolean,
    ): Boolean {
        val claimed =
            synchronized(lock) {
                if (!response.isActive) {
                    return@synchronized false
                }
                val current = if (isRegistration) registration else authentication
                if (current === response) {
                    false
                } else {
                    if (isRegistration) {
                        registration = response
                    } else {
                        authentication = response
                    }
                    true
                }
            }

        if (claimed) {
            response.invokeOnCompletion {
                synchronized(lock) {
                    if (isRegistration && registration === response) registration = null
                    if (!isRegistration && authentication === response) authentication = null
                }
            }
        }
        return claimed
    }
}
