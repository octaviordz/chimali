package com.chimali.fido2.data.crypto

import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.datastore.EncryptionWrapper
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.core.common.datastore.createUserPreferencesDataStore
import com.chimali.core.security.impl.AesGcmEncryptedMetadataService
import com.chimali.core.security.impl.Bip39MasterSeedGenerator
import com.chimali.core.security.impl.HmacMetadataLookupTokenService
import java.io.File
import java.security.KeyStore
import java.util.Base64
import java.util.UUID
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.runBlocking
import org.junit.After
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

/** Device-backed regression test for migrating legacy encrypted recovery preferences. */
class WalletRecoveryPreferenceMigrationTest {
    private val ownedKeyAliases = mutableSetOf<String>()

    @Test
    fun legacyBase64RecoveryPayloadMigratesToMutableBytesAndClearsString() =
        runBlocking {
            val context = InstrumentationRegistry.getInstrumentation().targetContext
            val testId = UUID.randomUUID().toString()
            val recoveryDirectory = File(context.filesDir, "hdk-device-tests/$testId")
            val recoveryFile = File(recoveryDirectory, "user-preferences.pb")
            var syntheticMnemonic: CharArray? = null
            var plaintext: ByteArray? = null
            var encryptedFixture: ByteArray? = null
            var expectedCiphertext: ByteArray? = null
            var provider: WalletMasterSeedProvider? = null
            var recoveredMnemonic: CharArray? = null
            try {
                assertTrue(
                    "Synthetic recovery fixture directory must be created",
                    recoveryDirectory.mkdirs() || recoveryDirectory.isDirectory,
                )
                val mnemonic = "synthetic recovery migration marker".toCharArray()
                syntheticMnemonic = mnemonic
                val plaintextBytes = mnemonic.concatToString().toByteArray(Charsets.UTF_8)
                plaintext = plaintextBytes
                val dataStore = createUserPreferencesDataStore { recoveryFile.absolutePath }
                val encryption = createIsolatedEncryptionWrapper(testId)
                val encrypted = encryption.encrypt(plaintextBytes)
                encryptedFixture = encrypted
                val expected = encrypted.copyOf()
                expectedCiphertext = expected
                val legacyEncodedCiphertext = Base64.getEncoder().encodeToString(encrypted)
                val activeProvider =
                    WalletMasterSeedProvider(
                        masterSeedGenerator = Bip39MasterSeedGenerator(),
                        dataStore = dataStore,
                        encryptionWrapper = encryption,
                        lookupTokenService = HmacMetadataLookupTokenService(),
                        encryptedMetadataService = AesGcmEncryptedMetadataService(),
                    )
                provider = activeProvider
                dataStore.updateData {
                    UserPreferences(encryptedWalletSeed = legacyEncodedCiphertext)
                }
                encrypted.fill(0)

                activeProvider.withSessionOwner(initialize = false) {
                    recoveredMnemonic = activeProvider.getMnemonic()
                }

                val persisted = dataStore.data.first()
                assertArrayEquals(requireNotNull(syntheticMnemonic), requireNotNull(recoveredMnemonic))
                assertTrue("Legacy Base64 field must be cleared", persisted.encryptedWalletSeed.isEmpty())
                assertArrayEquals(expected, persisted.encryptedWalletSeedCiphertext)
            } finally {
                recoveredMnemonic?.fill('\u0000')
                syntheticMnemonic?.fill('\u0000')
                plaintext?.fill(0)
                encryptedFixture?.fill(0)
                expectedCiphertext?.fill(0)
                try {
                    provider?.clearSession()
                } finally {
                    assertTrue(
                        "Synthetic recovery fixture directory must be removed",
                        recoveryDirectory.deleteRecursively(),
                    )
                }
            }
        }

    @After
    fun removeOwnedKeystoreAliases() {
        val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        ownedKeyAliases.forEach { alias ->
            keyStore.deleteEntry(alias)
            assertFalse("The isolated device-test key must be removed", keyStore.containsAlias(alias))
        }
        ownedKeyAliases.clear()
    }

    private fun createIsolatedEncryptionWrapper(testId: String): EncryptionWrapper {
        val alias = "chimali_device_test_$testId"
        val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        check(!keyStore.containsAlias(alias)) { "Refusing to reuse a pre-existing device-test key" }
        ownedKeyAliases += alias
        return EncryptionWrapper.forIsolatedTesting(alias)
    }
}
