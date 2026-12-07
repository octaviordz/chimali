package com.chimali.security

import androidx.test.ext.junit.runners.AndroidJUnit4
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.data.crypto.HmacSecretProcessor
import java.util.concurrent.CancellationException
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Implementation-authored test overlay for Android JCA and synthetic buffer ownership. */
@RunWith(AndroidJUnit4::class)
class HmacSecretProcessorDeviceTest {
    @Test
    fun processUsesAndroidJcaErasesOwnedSeedAndPreservesBorrowedSalt() = runBlocking {
        val provider = SyntheticSeedProvider(ByteArray(32) { (it + 3).toByte() })
        val salt = ByteArray(32) { (it + 19).toByte() }
        val borrowedSalt = salt.copyOf()
        var output: ByteArray? = null
        try {
            output = HmacSecretProcessor(provider).process("synthetic-credential", salt)
            assertNotNull("synthetic output expected", output)
            assertEquals(32, output!!.size)
            assertTrue(output.any { it != 0.toByte() })
            assertArrayEquals(borrowedSalt, salt)
            assertArrayEquals(ByteArray(32), provider.issuedRoot)
        } finally {
            output?.fill(0)
            salt.fill(0)
            borrowedSalt.fill(0)
            provider.clearSession()
        }
    }

    @Test
    fun discardedSessionOwnerResultIsErased() = runBlocking {
        val provider = SyntheticSeedProvider(ByteArray(32) { (it + 7).toByte() }, cancelAfterCallback = true)
        val salt = ByteArray(32) { (it + 29).toByte() }
        try {
            try {
                HmacSecretProcessor(provider).process("synthetic-credential", salt)
                throw AssertionError("synthetic owner handoff should cancel")
            } catch (_: CancellationException) {
                // Expected: synthetic provider discards the completed callback result.
            }
            assertNotNull(provider.discardedResult)
            assertArrayEquals(ByteArray(32), provider.discardedResult)
            assertArrayEquals(ByteArray(32), provider.issuedRoot)
            assertTrue(salt.any { it != 0.toByte() })
        } finally {
            salt.fill(0)
            provider.clearSession()
        }
    }

    @Test
    fun unsupportedExtensionIsOmittedWithoutAcquiringSeed() = runBlocking {
        val provider = SyntheticSeedProvider(ByteArray(32) { 0x41 })
        try {
            assertNull(HmacSecretProcessor(provider).process("synthetic-credential", Any()))
            assertNull(provider.issuedRoot)
        } finally {
            provider.clearSession()
        }
    }

    private class SyntheticSeedProvider(
        private val seed: ByteArray,
        private val cancelAfterCallback: Boolean = false,
    ) : MasterSeedProvider {
        var issuedRoot: ByteArray? = null
            private set
        var discardedResult: ByteArray? = null
            private set

        override suspend fun <T> withSessionOwner(
            initialize: Boolean,
            ownerKind: MasterSeedOwnerKind,
            operation: suspend (generation: Long) -> T,
        ): T {
            val result = operation(1L)
            if (cancelAfterCallback) {
                discardedResult = result as? ByteArray
                throw CancellationException("synthetic session-owner handoff cancellation")
            }
            return result
        }

        override fun cancelSessionOwners(ownerKind: MasterSeedOwnerKind) = Unit
        override fun sessionGeneration(): Long = 1L
        override fun isSessionGenerationCurrent(generation: Long): Boolean = generation == 1L
        override fun clearSession() {
            seed.fill(0)
            issuedRoot?.fill(0)
            discardedResult?.fill(0)
        }

        override suspend fun getMasterSeed(): ByteArray? = seed.copyOf().also { issuedRoot = it }
        override suspend fun getDeviceKeyPair(): HdkKeyPair? = error("unused by synthetic test")
        override suspend fun getMnemonic(): CharArray? = error("unused by synthetic test")
        override suspend fun importMnemonic(mnemonic: CharArray): ImportMnemonicResult = error("unused by synthetic test")
    }
}
