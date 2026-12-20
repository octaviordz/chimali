package com.chimali

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import java.lang.reflect.Modifier
import java.security.KeyPair
import java.security.PrivateKey
import java.security.Provider
import java.security.Security
import java.security.Signature
import java.util.Collections
import java.util.concurrent.CountDownLatch
import java.util.concurrent.TimeUnit
import java.util.concurrent.locks.ReentrantLock
import org.bouncycastle.jce.provider.BouncyCastleProvider
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNotSame
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith

private const val BC_PROVIDER_NAME = "BC"

/** Exercises production BC replacement and provider-name lookup with synthetic data. */
@RunWith(AndroidJUnit4::class)
class ProductionProviderRegistrationTest {
    private var originalState: ProviderStateSnapshot? = null

    @Before
    fun capturePriorProviderState() {
        originalState = ProviderStateSnapshot.captureWhileLocked(SecurityProviderRegistry, PROVIDER_REGISTRATION_LOCK)
    }

    @After
    fun restorePriorProviderState() {
        ProviderStateSnapshot.restoreWhileLocked(originalState, SecurityProviderRegistry, PROVIDER_REGISTRATION_LOCK)
    }

    @Test
    fun productionLoaderReplacesExistingProviderAndSupportsNameBasedMlDsa() {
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

        val provider = invokeReleaseMappedLoader(targetLoader)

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

            val cryptoClass = targetLoader.loadClass("va2")
            val generate = cryptoClass.getDeclaredMethod("a", ByteArray::class.java).apply { isAccessible = true }
            val sign =
                cryptoClass.getDeclaredMethod("b", PrivateKey::class.java, ByteArray::class.java).apply {
                    isAccessible =
                        true
                }
            assertTrue(
                "R8-mapped key-generation method must be static",
                java.lang.reflect.Modifier
                    .isStatic(generate.modifiers),
            )
            assertTrue(
                "R8-mapped signing method must be static",
                java.lang.reflect.Modifier
                    .isStatic(sign.modifiers),
            )
            val keyPair = generate.invoke(null, syntheticSeed) as KeyPair
            signature = sign.invoke(null, keyPair.private, syntheticMessage) as ByteArray
            val generatedSignature = requireNotNull(signature)

            val verifier = Signature.getInstance("ML-DSA-65", BC_PROVIDER_NAME)
            verifier.initVerify(keyPair.public)
            verifier.update(syntheticMessage)
            assertTrue("Provider-name ML-DSA verification must succeed", verifier.verify(generatedSignature))

            val changed = syntheticMessage.copyOf().also { it[it.lastIndex] = (it.last() + 1).toByte() }
            changedMessage = changed
            val changedVerifier = Signature.getInstance("ML-DSA-65", BC_PROVIDER_NAME)
            changedVerifier.initVerify(keyPair.public)
            changedVerifier.update(changed)
            assertFalse("Signature must reject changed synthetic data", changedVerifier.verify(generatedSignature))
        } finally {
            seed?.fill(0)
            message?.fill(0)
            changedMessage?.fill(0)
            signature?.fill(0)
        }
    }

    @Test
    fun concurrentLoaderCallsReturnTheSingleGloballyRegisteredProvider() {
        val targetLoader = InstrumentationRegistry.getInstrumentation().targetContext.classLoader
        val workerCount = 8
        val rounds = 20

        repeat(rounds) { round ->
            Security.removeProvider(BC_PROVIDER_NAME)
            val sentinel = RegistrationTestProvider()
            assertTrue(
                "Round $round must install the pre-existing synthetic provider",
                Security.insertProviderAt(sentinel, 1) > 0,
            )

            val ready = CountDownLatch(workerCount)
            val start = CountDownLatch(1)
            val finished = CountDownLatch(workerCount)
            val results = Collections.synchronizedList(mutableListOf<Provider>())
            val failures = Collections.synchronizedList(mutableListOf<Throwable>())

            repeat(workerCount) { worker ->
                Thread(
                    {
                        ready.countDown()
                        try {
                            check(start.await(5, TimeUnit.SECONDS)) { "Timed out waiting for concurrent start" }
                            results += invokeReleaseMappedLoader(targetLoader)
                        } catch (failure: Throwable) {
                            failures += failure
                        } finally {
                            finished.countDown()
                        }
                    },
                    "t260-provider-loader-$round-$worker",
                ).start()
            }

            assertTrue("Round $round workers must reach the start gate", ready.await(5, TimeUnit.SECONDS))
            start.countDown()
            assertTrue("Round $round workers must finish", finished.await(15, TimeUnit.SECONDS))
            assertTrue("Round $round must have no loader failures: $failures", failures.isEmpty())
            assertEquals("Round $round must record every worker result", workerCount, results.size)

            val registered = requireNotNull(Security.getProvider(BC_PROVIDER_NAME))
            assertTrue(
                "Round $round must return the globally registered provider from every call",
                results.all {
                    it ===
                        registered
                },
            )
            assertEquals(
                "Round $round bundled provider must remain first",
                1,
                Security.getProviders().indexOf(registered) + 1,
            )
        }
    }

    @Test
    fun incompleteSnapshotDoesNotMutateRegistryAndReleasesItsLock() {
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
    fun unknownSnapshotCleanupDoesNotChangeRegistryAndReleasesItsLock() {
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

    /** Calls the exact candidate's R8-rewritten production loader without relying on removed Kotlin object fields. */
    private fun invokeReleaseMappedLoader(targetLoader: ClassLoader): Provider {
        val loaderClass = targetLoader.loadClass("mv")
        val singletonField = loaderClass.getDeclaredField("a")
        singletonField.isAccessible = true
        val singleton = requireNotNull(singletonField.get(null))
        val method = loaderClass.getDeclaredMethod("a")
        method.isAccessible = true
        assertTrue(
            "R8 release loader registration method must remain synchronized",
            Modifier.isSynchronized(method.modifiers),
        )
        assertFalse("R8 release loader must synchronize on its singleton instance", Modifier.isStatic(method.modifiers))
        val provider = method.invoke(singleton)
        return provider as Provider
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
