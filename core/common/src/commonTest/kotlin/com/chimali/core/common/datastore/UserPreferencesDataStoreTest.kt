package com.chimali.core.common.datastore

import kotlin.random.Random
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertTrue
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.runTest
import okio.FileSystem

class UserPreferencesDataStoreTest {
    @Test
    fun failedOrCancelledRouteUpdatePreservesCommittedBorrowedPayload() =
        runTest {
            val fileSystem = FileSystem.SYSTEM
            val directory = FileSystem.SYSTEM_TEMPORARY_DIRECTORY / "chimali-prefs-${Random.nextLong()}"
            fileSystem.createDirectory(directory, mustCreate = true)
            val syntheticLegacyCiphertext = "synthetic-legacy-ciphertext"
            val syntheticCiphertext = "synthetic-ciphertext-bytes".encodeToByteArray()
            var committedBytes: ByteArray? = null

            try {
                val dataStore =
                    createUserPreferencesDataStore(
                        producePath = { (directory / "test_prefs.pb").toString() },
                    )
                dataStore.updateData {
                    it.copy(
                        encryptedWalletSeed = syntheticLegacyCiphertext,
                        encryptedWalletSeedCiphertext = syntheticCiphertext.clone(),
                        lastVisitedMainScreen = "vault/home",
                    )
                }
                val committed = dataStore.data.first()
                committedBytes = committed.encryptedWalletSeedCiphertext.clone()

                assertFailsWith<IllegalStateException> {
                    dataStore.updateData { current ->
                        current.copy(lastVisitedMainScreen = "fido2/home")
                        error("synthetic route update failure")
                    }
                }
                assertFailsWith<CancellationException> {
                    dataStore.updateData { current ->
                        current.copy(lastVisitedMainScreen = "fido2/home")
                        throw CancellationException("synthetic route update cancellation")
                    }
                }

                val afterFailures = dataStore.data.first()
                assertEquals("vault/home", afterFailures.lastVisitedMainScreen)
                assertEquals(syntheticLegacyCiphertext, afterFailures.encryptedWalletSeed)
                assertContentEquals(requireNotNull(committedBytes), afterFailures.encryptedWalletSeedCiphertext)
                assertContentEquals(syntheticCiphertext, committed.encryptedWalletSeedCiphertext)
            } finally {
                syntheticCiphertext.fill(0)
                committedBytes?.fill(0)
                fileSystem.deleteRecursively(directory)
            }
        }

    @Test
    fun testDataStoreCreateAndUpdate() =
        runTest {
            val fileSystem = FileSystem.SYSTEM
            val directory = FileSystem.SYSTEM_TEMPORARY_DIRECTORY / "chimali-prefs-${Random.nextLong()}"
            fileSystem.createDirectory(directory, mustCreate = true)

            try {
                val dataStore =
                    createUserPreferencesDataStore(
                        producePath = { (directory / "test_prefs.pb").toString() },
                    )

                // Default value
                val defaultPrefs = dataStore.data.first()
                assertEquals(0, defaultPrefs.migrationVersion)
                assertEquals(false, defaultPrefs.migrationCompleted)
                assertEquals(false, defaultPrefs.onboardingCompleted)
                assertEquals(false, defaultPrefs.vaultFeatureEnabled)
                assertEquals(false, defaultPrefs.passkeyAuthenticatorFeatureEnabled)
                assertEquals("", defaultPrefs.lastVisitedMainScreen)

                // Update value
                dataStore.updateData { prefs ->
                    prefs.copy(
                        migrationVersion = 1,
                        migrationCompleted = true,
                        maxCredentialCount = 42,
                        onboardingCompleted = true,
                        vaultFeatureEnabled = true,
                        passkeyAuthenticatorFeatureEnabled = false,
                        lastVisitedMainScreen = "vault/home",
                    )
                }

                val updatedPrefs = dataStore.data.first()
                assertEquals(1, updatedPrefs.migrationVersion)
                assertTrue(updatedPrefs.migrationCompleted)
                assertEquals(42, updatedPrefs.maxCredentialCount)
                assertTrue(updatedPrefs.onboardingCompleted)
                assertTrue(updatedPrefs.vaultFeatureEnabled)
                assertEquals(false, updatedPrefs.passkeyAuthenticatorFeatureEnabled)
                assertEquals("vault/home", updatedPrefs.lastVisitedMainScreen)
            } finally {
                fileSystem.deleteRecursively(directory)
            }
        }
}
