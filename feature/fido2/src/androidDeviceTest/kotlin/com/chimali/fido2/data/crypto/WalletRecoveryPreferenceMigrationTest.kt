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
            recoveryDirectory.mkdirs()

            val syntheticMnemonic = "synthetic recovery migration marker".toCharArray()
            val plaintext = syntheticMnemonic.concatToString().toByteArray(Charsets.UTF_8)
            val dataStore = createUserPreferencesDataStore { recoveryFile.absolutePath }
            val encryption = createIsolatedEncryptionWrapper(testId)
            val encryptedFixture = encryption.encrypt(plaintext)
            val expectedCiphertext = encryptedFixture.copyOf()
            val legacyEncodedCiphertext = Base64.getEncoder().encodeToString(encryptedFixture)
            val provider =
                WalletMasterSeedProvider(
                    masterSeedGenerator = Bip39MasterSeedGenerator(),
                    dataStore = dataStore,
                    encryptionWrapper = encryption,
                    lookupTokenService = HmacMetadataLookupTokenService(),
                    encryptedMetadataService = AesGcmEncryptedMetadataService(),
                )
            var recoveredMnemonic: CharArray? = null
            try {
                dataStore.updateData {
                    UserPreferences(encryptedWalletSeed = legacyEncodedCiphertext)
                }
                encryptedFixture.fill(0)

                provider.withSessionOwner(initialize = false) {
                    recoveredMnemonic = provider.getMnemonic()
                }

                val persisted = dataStore.data.first()
                assertArrayEquals(syntheticMnemonic, requireNotNull(recoveredMnemonic))
                assertTrue("Legacy Base64 field must be cleared", persisted.encryptedWalletSeed.isEmpty())
                assertArrayEquals(expectedCiphertext, persisted.encryptedWalletSeedCiphertext)
            } finally {
                recoveredMnemonic?.fill('\u0000')
                syntheticMnemonic.fill('\u0000')
                plaintext.fill(0)
                encryptedFixture.fill(0)
                expectedCiphertext.fill(0)
                provider.clearSession()
                recoveryDirectory.deleteRecursively()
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
