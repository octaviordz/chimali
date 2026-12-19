package com.chimali

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.data.crypto.PostQuantumCrypto
import com.chimali.fido2.util.crypto.BouncyCastleLoader
import java.security.Provider
import java.security.Security
import java.util.concurrent.locks.ReentrantLock
import org.bouncycastle.jce.provider.BouncyCastleProvider
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNotSame
import org.junit.Assert.assertNull
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises production BC replacement and provider-name lookup with synthetic data. */
@RunWith(AndroidJUnit4::class)
class ProductionProviderRegistrationTest {
    private var originalProvider: Provider? = null
    private var originalPosition: Int? = null
    private var providerBeforeProductionLoader: Provider? = null

    @Before
    fun preservePriorProviderState() {
        PROVIDER_REGISTRATION_LOCK.lock()
        originalProvider = Security.getProvider(BouncyCastleProvider.PROVIDER_NAME)
        originalPosition =
            originalProvider?.let { provider ->
                Security.getProviders().indexOfFirst { it === provider } + 1
            }

        val targetLoader = InstrumentationRegistry.getInstrumentation().targetContext.classLoader
        val registered = Security.getProvider(BouncyCastleProvider.PROVIDER_NAME)
        val targetProviderClass = targetLoader.loadClass(BouncyCastleProvider::class.java.name)
        if (registered == null || registered.javaClass === targetProviderClass) {
            Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
            val sentinel = RegistrationTestProvider()
            val insertedPosition = Security.insertProviderAt(sentinel, 1)
            assertTrue("Synthetic existing provider must be registered", insertedPosition > 0)
            assertSame(sentinel, Security.getProvider(BouncyCastleProvider.PROVIDER_NAME))
        }

        providerBeforeProductionLoader = Security.getProvider(BouncyCastleProvider.PROVIDER_NAME)
        assertNotNull("Test must start with a pre-existing BC provider", providerBeforeProductionLoader)
    }

    @After
    fun restorePriorProviderState() {
        var restorationFailure: Throwable? = null
        try {
            try {
                Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
            } catch (failure: Throwable) {
                restorationFailure = failure
            }

            try {
                val prior = originalProvider
                if (prior == null) {
                    assertNull(
                        "BC registration must be absent after cleanup when it was initially absent",
                        Security.getProvider(BouncyCastleProvider.PROVIDER_NAME),
                    )
                } else {
                    val expectedPosition = requireNotNull(originalPosition)
                    val insertedPosition = Security.insertProviderAt(prior, expectedPosition)
                    assertEquals(
                        "Prior provider must be inserted at its captured position",
                        expectedPosition,
                        insertedPosition,
                    )
                    assertSame(
                        "Prior provider object must be restored",
                        prior,
                        Security.getProvider(BouncyCastleProvider.PROVIDER_NAME),
                    )
                    assertEquals(
                        "Prior provider position must be restored",
                        expectedPosition,
                        Security.getProviders().indexOfFirst { it === prior } + 1,
                    )
                }
            } catch (failure: Throwable) {
                restorationFailure?.addSuppressed(failure) ?: run { restorationFailure = failure }
            }
        } finally {
            if (PROVIDER_REGISTRATION_LOCK.isHeldByCurrentThread) {
                PROVIDER_REGISTRATION_LOCK.unlock()
            }
        }

        restorationFailure?.let { failure ->
            throw AssertionError("Failed to restore original global BC provider state", failure)
        }
    }

    @Test
    fun productionLoaderReplacesExistingProviderAndSupportsNameBasedMlDsa() {
        val existing = requireNotNull(providerBeforeProductionLoader)
        assertSame("No concurrent test may replace BC before this assertion", existing, Security.getProvider("BC"))

        val provider = BouncyCastleLoader.ensureRegistered()
        val targetLoader = InstrumentationRegistry.getInstrumentation().targetContext.classLoader
        val targetProviderClass = targetLoader.loadClass(BouncyCastleProvider::class.java.name)

        assertNotSame("Production loader must replace a non-bundled provider", existing, provider)
        assertSame("Loader result must be globally registered", provider, Security.getProvider("BC"))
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

            val crypto = PostQuantumCrypto()
            assertSame(
                "Production crypto must keep using the registered provider",
                provider,
                Security.getProvider("BC"),
            )
            assertTrue("Production provider-name ML-DSA capability lookup must succeed", crypto.isMlDsaSupported())
            val keyPair = requireNotNull(crypto.generateMlDsaKeyPair(syntheticSeed))
            val generatedSignature = requireNotNull(crypto.sign(keyPair.private, syntheticMessage))
            signature = generatedSignature
            assertTrue(
                "Production provider-name verification must succeed",
                crypto.verify(keyPair.public, syntheticMessage, generatedSignature),
            )

            val changed = syntheticMessage.copyOf().also { it[it.lastIndex] = (it.last() + 1).toByte() }
            changedMessage = changed
            assertFalse(
                "Signature must reject changed synthetic data",
                crypto.verify(keyPair.public, changed, generatedSignature),
            )
            assertSame("Bundled provider must remain first", provider, Security.getProviders()[0])
        } finally {
            seed?.fill(0)
            message?.fill(0)
            changedMessage?.fill(0)
            signature?.fill(0)
        }
    }

    private class RegistrationTestProvider :
        Provider(BouncyCastleProvider.PROVIDER_NAME, 1.0, "synthetic provider used only to test replacement")

    private companion object {
        val PROVIDER_REGISTRATION_LOCK = ReentrantLock(true)
    }
}
