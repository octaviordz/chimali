package com.chimali.fido2.data.crypto

import androidx.test.ext.junit.runners.AndroidJUnit4
import com.chimali.core.common.datastore.EncryptionWrapper
import java.security.KeyStore
import java.util.UUID
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Device checks that isolated test aliases cannot collide with production or existing keys. */
@RunWith(AndroidJUnit4::class)
class EncryptionWrapperAliasIsolationTest {
    @Test
    fun preExistingDeviceTestAliasIsNotReusedOrDeleted() {
        val alias = "chimali_device_test_${UUID.randomUUID()}"
        val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        check(!keyStore.containsAlias(alias)) { "Unexpected collision for isolated device-test alias" }

        try {
            EncryptionWrapper.forIsolatedTesting(alias)
            var rejected = false
            try {
                createWrapperForUnclaimedAlias(alias, keyStore)
            } catch (_: IllegalStateException) {
                rejected = true
            }

            assertTrue("An existing alias must not be reused", rejected)
            assertTrue("A pre-existing alias must not be deleted", keyStore.containsAlias(alias))
        } finally {
            keyStore.deleteEntry(alias)
            assertFalse("The synthetic collision key must be removed by its owner", keyStore.containsAlias(alias))
        }
    }

    @Test
    fun isolatedEncryptionFactoryRejectsProductionAndUnscopedAliases() {
        listOf("chimali_datastore_key", "unscoped_alias", "chimali_device_test_").forEach { alias ->
            var rejected = false
            try {
                EncryptionWrapper.forIsolatedTesting(alias)
            } catch (_: IllegalArgumentException) {
                rejected = true
            }

            assertTrue("The isolated factory must reject alias '$alias'", rejected)
        }
    }

    private fun createWrapperForUnclaimedAlias(
        alias: String,
        keyStore: KeyStore,
    ): EncryptionWrapper {
        check(!keyStore.containsAlias(alias)) { "Refusing to reuse a pre-existing device-test key" }
        return EncryptionWrapper.forIsolatedTesting(alias)
    }
}
