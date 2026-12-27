package com.chimali

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.util.crypto.BouncyCastleLoader
import java.security.KeyPairGenerator
import java.security.Provider
import java.security.SecureRandom
import java.security.Security
import java.security.Signature
import java.util.concurrent.locks.ReentrantLock
import org.bouncycastle.jcajce.spec.MLDSAParameterSpec
import org.bouncycastle.jce.provider.BouncyCastleProvider
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNotSame
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

private const val BC_PROVIDER_NAME = "BC"

/** Exercises production BC replacement and provider-name lookup with synthetic data. */
@RunWith(AndroidJUnit4::class)
class ProductionProviderRegistrationTest {
    @Test
    fun productionLoaderReplacesExistingProviderAndSupportsNameBasedMlDsa() =
        synchronized(Security::class.java) {
            // ChimaliApplication starts an asynchronous provider warm-up during target-process startup.
            // Use the same monitor as BouncyCastleLoader so that startup cannot race this registry
            // snapshot, sentinel setup, production-loader call, assertions, or restoration.
            val originalState = ProviderStateSnapshot.capture(SecurityProviderRegistry)
            try {
                verifyProductionLoaderReplacement()
            } finally {
                originalState.restore(SecurityProviderRegistry)
            }
        }

    private fun verifyProductionLoaderReplacement() {
        val targetLoader = InstrumentationRegistry.getInstrumentation().targetContext.classLoader
        val targetProviderClass = targetLoader.loadClass(BouncyCastleProvider::class.java.name)
        val registered = Security.getProvider(BC_PROVIDER_NAME)
        val providerBranch =
            when {
                registered == null -> {
                    Security.removeProvider(BC_PROVIDER_NAME)
                    val sentinel = RegistrationTestProvider()
                    val insertedPosition = Security.insertProviderAt(sentinel, 1)
                    assertTrue("Synthetic pre-existing provider must be registered", insertedPosition > 0)
                    assertSame(sentinel, Security.getProvider(BC_PROVIDER_NAME))
                    "synthetic-sentinel:bc-absent"
                }

                registered.javaClass === targetProviderClass -> {
                    Security.removeProvider(BC_PROVIDER_NAME)
                    val sentinel = RegistrationTestProvider()
                    val insertedPosition = Security.insertProviderAt(sentinel, 1)
                    assertTrue("Synthetic pre-existing provider must be registered", insertedPosition > 0)
                    assertSame(sentinel, Security.getProvider(BC_PROVIDER_NAME))
                    "synthetic-sentinel:target-provider-preinstalled"
                }

                else -> "existing-provider:${registered.javaClass.name}"
            }
        val preexistingProvider = requireNotNull(Security.getProvider(BC_PROVIDER_NAME))
        println(
            "T260_PROVIDER_STATE PRE_LOADER_BC_BRANCH=$providerBranch " +
                "PRE_LOADER_BC_CLASS=${preexistingProvider.javaClass.name}",
        )

        val provider = BouncyCastleLoader.ensureRegistered()

        assertNotSame("Production loader must replace a non-bundled provider", preexistingProvider, provider)
        assertSame("Loader result must be globally registered", provider, Security.getProvider(BC_PROVIDER_NAME))
        assertEquals("Bundled BC must take priority", 1, Security.getProviders().indexOf(provider) + 1)
        assertSame("Provider must use the target APK class", targetProviderClass, provider.javaClass)
        assertSame("Provider must come from the target APK", targetLoader, provider.javaClass.classLoader)
        assertNotNull(
            "ML-DSA KeyFactory lookup must resolve by provider name",
            provider.getService("KeyFactory", "ML-DSA-65"),
        )
        assertNotNull(
            "ML-DSA Signature lookup must resolve by provider name",
            provider.getService("Signature", "ML-DSA-65"),
        )

        var seed: ByteArray? = null
        var message: ByteArray? = null
        var changedMessage: ByteArray? = null
        var signature: ByteArray? = null
        try {
            seed = ByteArray(32) { (it + 1).toByte() }
            message = "synthetic-provider-registration-check".encodeToByteArray()
            val syntheticSeed = requireNotNull(seed)
            val syntheticMessage = requireNotNull(message)

            assertSame("Registered provider must remain selected", provider, Security.getProvider(BC_PROVIDER_NAME))
            val keyPairGenerator = KeyPairGenerator.getInstance("ML-DSA-65", BC_PROVIDER_NAME)
            keyPairGenerator.initialize(MLDSAParameterSpec.ml_dsa_65, SecureRandom(syntheticSeed))
            val keyPair = keyPairGenerator.generateKeyPair()
            val signer = Signature.getInstance("ML-DSA-65", BC_PROVIDER_NAME)
            signer.initSign(keyPair.private)
            signer.update(syntheticMessage)
            val generatedSignature = signer.sign()
            signature = generatedSignature
            assertTrue(
                "Provider-name ML-DSA verification must succeed",
                Signature.getInstance("ML-DSA-65", BC_PROVIDER_NAME)
                    .apply {
                        initVerify(keyPair.public)
                        update(syntheticMessage)
                    }.verify(generatedSignature),
            )

            val changed = syntheticMessage.copyOf().also { it[it.lastIndex] = (it.last() + 1).toByte() }
            changedMessage = changed
            assertFalse(
                "Signature must reject changed synthetic data",
                Signature.getInstance("ML-DSA-65", BC_PROVIDER_NAME)
                    .apply {
                        initVerify(keyPair.public)
                        update(changed)
                    }.verify(generatedSignature),
            )
            assertSame("Bundled provider must remain first", provider, Security.getProviders()[0])
        } finally {
            seed?.fill(0)
            message?.fill(0)
            changedMessage?.fill(0)
            signature?.fill(0)
        }
    }

    @Test
    fun incompleteSnapshotDoesNotMutateRegistryAndReleasesItsLock() =
        synchronized(Security::class.java) {
            val before = Security.getProviders()
            val lock = ReentrantLock(true)
            var snapshotFailure: Throwable? = null

            try {
                ProviderStateSnapshot.captureWhileLocked(SecurityProviderRegistry, lock) {
                    error("injected failure after provider object capture")
                }
            } catch (failure: IllegalStateException) {
                snapshotFailure = failure
            }

            assertNotNull("Injected incomplete-snapshot failure must propagate", snapshotFailure)
            assertFalse("Lock must be released when snapshot capture fails", lock.isLocked)
            assertSameProviderList(
                "Registry must remain unchanged when the snapshot is incomplete",
                before,
                Security.getProviders(),
            )
        }

    @Test
    fun unknownSnapshotCleanupDoesNotChangeRegistryAndReleasesItsLock() =
        synchronized(Security::class.java) {
            val before = Security.getProviders()
            val lock = ReentrantLock(true)
            lock.lock()

            ProviderStateSnapshot.restoreWhileLocked(null, SecurityProviderRegistry, lock)

            assertFalse("Lock must be released when no complete snapshot exists", lock.isLocked)
            assertSameProviderList(
                "Unknown initial state must not trigger registry mutation",
                before,
                Security.getProviders(),
            )
        }

    @Test
    fun restorationFailureRemainsVisibleAndReleasesItsLock() {
        val provider = RegistrationTestProvider()
        val registry = FailingProviderRegistry(provider)
        val snapshot = ProviderStateSnapshot.capture(registry)
        val lock = ReentrantLock(true)
        lock.lock()
        var restorationFailure: AssertionError? = null

        try {
            ProviderStateSnapshot.restoreWhileLocked(snapshot, registry, lock)
        } catch (failure: AssertionError) {
            restorationFailure = failure
        }

        assertNotNull("Failed removal/restoration must not be reported as success", restorationFailure)
        assertEquals("Removal failure must be attempted", 1, registry.removeAttempts)
        assertEquals("Restoration must still be attempted after removal failure", 1, registry.insertAttempts)
        assertFalse("Lock must be released after restoration failure", lock.isLocked)
    }

    private class RegistrationTestProvider :
        Provider(BC_PROVIDER_NAME, 1.0, "synthetic provider used only to test replacement")

    private class FailingProviderRegistry(
        private val existing: Provider,
    ) : ProviderRegistry {
        var removeAttempts = 0
        var insertAttempts = 0

        override fun getProvider(name: String): Provider? = existing.takeIf { it.name == name }

        override fun getProviders(): Array<Provider> = arrayOf(existing)

        override fun removeProvider(name: String) {
            removeAttempts += 1
            error("injected removal failure")
        }

        override fun insertProviderAt(
            provider: Provider,
            position: Int,
        ): Int {
            insertAttempts += 1
            return -1
        }
    }

    private fun assertSameProviderList(
        message: String,
        expected: Array<Provider>,
        actual: Array<Provider>,
    ) {
        assertEquals(message, expected.size, actual.size)
        expected.indices.forEach { index -> assertSame(message, expected[index], actual[index]) }
    }

    private companion object {
        val PROVIDER_REGISTRATION_LOCK = ReentrantLock(true)
    }
}

/** A read/write seam used only by snapshot capture and fault-injection assertions. */
private interface ProviderRegistry {
    fun getProvider(name: String): Provider?

    fun getProviders(): Array<Provider>

    fun removeProvider(name: String)

    fun insertProviderAt(
        provider: Provider,
        position: Int,
    ): Int
}

private object SecurityProviderRegistry : ProviderRegistry {
    override fun getProvider(name: String): Provider? = Security.getProvider(name)

    override fun getProviders(): Array<Provider> = Security.getProviders()

    override fun removeProvider(name: String) {
        Security.removeProvider(name)
    }

    override fun insertProviderAt(
        provider: Provider,
        position: Int,
    ): Int = Security.insertProviderAt(provider, position)
}

/** Restores global provider state only after a complete, internally consistent snapshot exists. */
private class ProviderStateSnapshot private constructor(
    val provider: Provider?,
    val position: Int?,
) {
    fun restore(registry: ProviderRegistry) {
        var failure: Throwable? = null
        try {
            registry.removeProvider(BC_PROVIDER_NAME)
        } catch (removeFailure: Throwable) {
            failure = removeFailure
        }

        try {
            if (provider == null) {
                check(
                    registry.getProvider(BC_PROVIDER_NAME) == null,
                ) { "BC provider remained registered after removal" }
            } else {
                val expectedPosition = requireNotNull(position)
                val insertedPosition = registry.insertProviderAt(provider, expectedPosition)
                check(insertedPosition == expectedPosition) {
                    "Prior BC provider insert returned $insertedPosition; expected $expectedPosition"
                }
                check(
                    registry.getProvider(BC_PROVIDER_NAME) === provider,
                ) { "Prior BC provider object was not restored" }
                val actualPosition = registry.getProviders().indexOfFirst { it === provider } + 1
                check(actualPosition == expectedPosition) {
                    "Prior BC provider position is $actualPosition; expected $expectedPosition"
                }
            }
        } catch (restoreFailure: Throwable) {
            failure?.addSuppressed(restoreFailure) ?: run { failure = restoreFailure }
        }

        failure?.let { throw AssertionError("Failed to restore captured BC provider state", it) }
    }

    companion object {
        fun capture(
            registry: ProviderRegistry,
            afterProviderRead: () -> Unit = {},
        ): ProviderStateSnapshot {
            val providerList = registry.getProviders()
            val provider = registry.getProvider(BC_PROVIDER_NAME)
            afterProviderRead()
            val position = provider?.let { providerList.indexOfFirst { it === provider } + 1 }
            check(provider == null || position != null && position > 0) {
                "BC provider was not present in the captured provider list"
            }
            check(registry.getProvider(BC_PROVIDER_NAME) === provider) { "BC provider changed during state capture" }
            val currentProviders = registry.getProviders()
            check(sameProviderList(providerList, currentProviders)) { "Provider list changed during state capture" }
            return ProviderStateSnapshot(provider, position)
        }

        fun captureWhileLocked(
            registry: ProviderRegistry,
            lock: ReentrantLock,
            afterProviderRead: () -> Unit = {},
        ): ProviderStateSnapshot {
            lock.lock()
            return try {
                capture(registry, afterProviderRead)
            } catch (failure: Throwable) {
                if (lock.isHeldByCurrentThread) lock.unlock()
                throw failure
            }
        }

        fun restoreWhileLocked(
            snapshot: ProviderStateSnapshot?,
            registry: ProviderRegistry,
            lock: ReentrantLock,
        ) {
            try {
                snapshot?.restore(registry)
            } finally {
                if (lock.isHeldByCurrentThread) lock.unlock()
            }
        }

        private fun sameProviderList(
            first: Array<Provider>,
            second: Array<Provider>,
        ): Boolean = first.size == second.size && first.indices.all { first[it] === second[it] }
    }
}
