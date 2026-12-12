package com.chimali.navigation

import androidx.datastore.core.CorruptionException
import androidx.datastore.core.DataStore
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.fido2.presentation.navigation.Fido2Destinations
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.catch
import kotlinx.coroutines.flow.map

data class AppRoutingState(
    val onboardingCompleted: Boolean,
    val vaultEnabled: Boolean,
    val passkeyEnabled: Boolean,
    val lastVisitedMainScreen: String,
) {
    val hasVaultAndPasskeyEnabled: Boolean = vaultEnabled && passkeyEnabled

    val mainRoute: String
        get() =
            when {
                !vaultEnabled && !passkeyEnabled -> Fido2Destinations.HOME_ROUTE
                hasVaultAndPasskeyEnabled -> normalizedLastVisitedMainScreen()
                vaultEnabled -> AppDestinations.VAULT_ROUTE
                else -> Fido2Destinations.HOME_ROUTE
            }

    fun normalizedLastVisitedMainScreen(): String =
        when (lastVisitedMainScreen) {
            AppDestinations.VAULT_ROUTE,
            Fido2Destinations.HOME_ROUTE,
            -> lastVisitedMainScreen
            else -> AppDestinations.defaultMainRoute(vaultEnabled, passkeyEnabled)
        }

    companion object {
        fun from(preferences: UserPreferences): AppRoutingState =
            AppRoutingState(
                onboardingCompleted = preferences.onboardingCompleted,
                vaultEnabled = preferences.vaultFeatureEnabled,
                passkeyEnabled = preferences.passkeyAuthenticatorFeatureEnabled,
                lastVisitedMainScreen = preferences.lastVisitedMainScreen,
            )
    }
}

/** Projects borrowed DataStore snapshots to navigation-only state before Compose retains them. */
internal fun DataStore<UserPreferences>.routingStateFlow(): Flow<AppRoutingState> =
    data
        .catch { exception ->
            if (exception is CorruptionException) {
                emit(UserPreferences())
            } else {
                throw exception
            }
        }.map(AppRoutingState::from)

/** Persists route selection with a copy; DataStore retains ownership of the source snapshot. */
internal suspend fun DataStore<UserPreferences>.persistSelectedRoute(route: String) {
    updateData { preferences -> preferences.copy(lastVisitedMainScreen = route) }
}
