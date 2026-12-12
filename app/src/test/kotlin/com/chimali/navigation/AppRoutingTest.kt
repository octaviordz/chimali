package com.chimali.navigation

import androidx.datastore.core.CorruptionException
import androidx.datastore.core.DataStore
import com.chimali.core.common.datastore.UserPreferences
import java.io.IOException
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.toList
import kotlinx.coroutines.runBlocking
import org.junit.jupiter.api.Assertions.assertArrayEquals
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertFalse
import org.junit.jupiter.api.Assertions.assertSame
import org.junit.jupiter.api.Assertions.assertThrows
import org.junit.jupiter.api.Assertions.assertTrue
import org.junit.jupiter.api.Test

class AppRoutingTest {
    @Test
    fun `from maps onboarding and selection flags`() {
        val preferences =
            UserPreferences(
                onboardingCompleted = true,
                vaultFeatureEnabled = true,
                passkeyAuthenticatorFeatureEnabled = false,
                lastVisitedMainScreen = AppDestinations.VAULT_ROUTE,
            )

        val routingState = AppRoutingState.from(preferences)

        assertTrue(routingState.onboardingCompleted)
        assertTrue(routingState.vaultEnabled)
        assertFalse(routingState.passkeyEnabled)
        assertEquals(AppDestinations.VAULT_ROUTE, routingState.mainRoute)
    }

    @Test
    fun `from projects routing fields without retaining recovery payload`() {
        val recoveryMarker = "synthetic-recovery-ciphertext-marker"
        val ciphertext = recoveryMarker.encodeToByteArray()
        val preferences =
            UserPreferences(
                encryptedWalletSeed = recoveryMarker,
                encryptedWalletSeedCiphertext = ciphertext,
                onboardingCompleted = true,
                vaultFeatureEnabled = true,
                passkeyAuthenticatorFeatureEnabled = false,
                lastVisitedMainScreen = AppDestinations.VAULT_ROUTE,
            )

        try {
            val routingState = AppRoutingState.from(preferences)

            assertEquals(
                AppRoutingState(
                    onboardingCompleted = true,
                    vaultEnabled = true,
                    passkeyEnabled = false,
                    lastVisitedMainScreen = AppDestinations.VAULT_ROUTE,
                ),
                routingState,
            )
            assertFalse(routingState.toString().contains(recoveryMarker))
        } finally {
            ciphertext.fill(0)
        }
    }

    @Test
    fun `normalizedLastVisitedMainScreen falls back to passkey when both features are enabled`() {
        val routingState =
            AppRoutingState(
                onboardingCompleted = true,
                vaultEnabled = true,
                passkeyEnabled = true,
                lastVisitedMainScreen = "",
            )

        assertEquals("fido2/home", routingState.normalizedLastVisitedMainScreen())
        assertEquals("fido2/home", routingState.mainRoute)
    }

    @Test
    fun `routing flow projects borrowed snapshots and defaults only on corruption`() {
        val marker = "synthetic-encrypted-recovery-marker"
        val encryptedBytes = marker.encodeToByteArray()
        val source = UserPreferences(encryptedWalletSeed = marker, encryptedWalletSeedCiphertext = encryptedBytes)
        val store =
            RoutingTestDataStore(
                data =
                    flow {
                        emit(source)
                        throw CorruptionException("synthetic corruption", null)
                    },
                current = source,
            )

        val states = runBlocking { store.routingStateFlow().toList() }

        assertEquals(listOf(AppRoutingState.from(source), AppRoutingState.from(UserPreferences())), states)
        assertEquals(marker, source.encryptedWalletSeed)
        assertArrayEquals(marker.encodeToByteArray(), source.encryptedWalletSeedCiphertext)
    }

    @Test
    fun `routing flow propagates read failure and cancellation`() {
        val source = UserPreferences(onboardingCompleted = true)
        val failure = IOException("synthetic datastore read failure")
        val failedStore =
            RoutingTestDataStore(
                flow {
                    emit(source)
                    throw failure
                },
                source,
            )
        val observed = mutableListOf<AppRoutingState>()

        val thrownFailure =
            assertThrows(IOException::class.java) {
                runBlocking { failedStore.routingStateFlow().toList(observed) }
            }

        assertSame(failure, thrownFailure)
        assertEquals(listOf(AppRoutingState.from(source)), observed)
        val cancelledStore =
            RoutingTestDataStore(flow { throw CancellationException("synthetic cancellation") }, source)
        assertThrows(CancellationException::class.java) {
            runBlocking { cancelledStore.routingStateFlow().toList() }
        }
    }

    @Test
    fun `route persistence copies source and propagates update failure and cancellation`() {
        val marker = "synthetic-encrypted-recovery-marker"
        val encryptedBytes = marker.encodeToByteArray()
        val source =
            UserPreferences(
                encryptedWalletSeed = marker,
                encryptedWalletSeedCiphertext = encryptedBytes,
                lastVisitedMainScreen = "vault/home",
            )
        val successfulStore = RoutingTestDataStore(flowOf(source), source)

        runBlocking { successfulStore.persistSelectedRoute("fido2/home") }

        assertEquals("vault/home", source.lastVisitedMainScreen)
        assertSame(encryptedBytes, source.encryptedWalletSeedCiphertext)
        assertEquals("fido2/home", successfulStore.current.lastVisitedMainScreen)
        assertSame(encryptedBytes, successfulStore.current.encryptedWalletSeedCiphertext)

        val failedStore =
            RoutingTestDataStore(flowOf(source), source).apply {
                updateFailure = IllegalStateException("synthetic update failure")
            }
        assertThrows(IllegalStateException::class.java) {
            runBlocking { failedStore.persistSelectedRoute("vault/home") }
        }
        assertEquals("vault/home", source.lastVisitedMainScreen)
        assertSame(encryptedBytes, source.encryptedWalletSeedCiphertext)

        val cancelledStore =
            RoutingTestDataStore(flowOf(source), source).apply {
                updateFailure = CancellationException("synthetic update cancellation")
            }
        assertThrows(CancellationException::class.java) {
            runBlocking { cancelledStore.persistSelectedRoute("vault/home") }
        }
        assertEquals("vault/home", source.lastVisitedMainScreen)
        encryptedBytes.fill(0)
    }
}

private class RoutingTestDataStore(
    override val data: Flow<UserPreferences>,
    var current: UserPreferences,
) : DataStore<UserPreferences> {
    var updateFailure: Throwable? = null

    override suspend fun updateData(transform: suspend (t: UserPreferences) -> UserPreferences): UserPreferences {
        updateFailure?.let { throw it }
        return transform(current).also { current = it }
    }
}
