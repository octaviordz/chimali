package com.chimali

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.data.crypto.PostQuantumCrypto
import com.chimali.fido2.util.crypto.BouncyCastleLoader
import java.security.Security
import org.bouncycastle.jce.provider.BouncyCastleProvider
import org.junit.After
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises the production BC registration and provider-name lookup path with synthetic data. */
@RunWith(AndroidJUnit4::class)
class ProductionProviderRegistrationTest {
    private var priorProvider: java.security.Provider? = null
    private var priorProviderPosition: Int? = null

    @Before
    fun preservePriorProviderState() {
        priorProvider = Security.getProvider(BouncyCastleProvider.PROVIDER_NAME)
        priorProviderPosition =
            priorProvider?.let { provider ->
                Security.getProviders().indexOfFirst { it.name == provider.name } + 1
            }
        Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
    }

    @After
    fun restorePriorProviderState() {
        Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
        priorProvider?.let { provider ->
            Security.insertProviderAt(provider, requireNotNull(priorProviderPosition))
        }
    }

    @Test
    fun productionLoaderRegistersBundledProviderForNameBasedMlDsaOperations() {
        val provider = BouncyCastleLoader.ensureRegistered()
        val targetLoader = InstrumentationRegistry.getInstrumentation().targetContext.classLoader

        assertSame(
            "Loader result must be the globally registered BC provider",
            provider,
            Security.getProvider(BouncyCastleProvider.PROVIDER_NAME),
        )
        assertEquals("Bundled BC must take priority", 1, Security.getProviders().indexOf(provider) + 1)
        assertSame("Provider must come from the target APK", targetLoader, provider.javaClass.classLoader)
        assertNotNull(
            "Name-based ML-DSA KeyFactory lookup must resolve",
            provider.getService("KeyFactory", "ML-DSA-65"),
        )
        assertNotNull(
            "Name-based ML-DSA Signature lookup must resolve",
            provider.getService("Signature", "ML-DSA-65"),
        )

        val seed = ByteArray(32) { (it + 1).toByte() }
        val message = "synthetic-provider-registration-check".encodeToByteArray()
        var signature: ByteArray? = null
        try {
            val crypto = PostQuantumCrypto()
            assertSame(
                "Production crypto initialization must retain the registered provider",
                provider,
                Security.getProvider(BouncyCastleProvider.PROVIDER_NAME),
            )
            assertTrue("ML-DSA-65 must be available by the production provider name", crypto.isMlDsaSupported())
            val keyPair = requireNotNull(crypto.generateMlDsaKeyPair(seed))
            signature = requireNotNull(crypto.sign(keyPair.private, message))
            assertTrue(
                "Production provider-name verification must succeed",
                crypto.verify(keyPair.public, message, signature),
            )
            val changedMessage = message.copyOf().also { it[it.lastIndex] = (it.last() + 1).toByte() }
            try {
                assertFalse(
                    "Signature must reject changed synthetic data",
                    crypto.verify(keyPair.public, changedMessage, signature),
                )
            } finally {
                changedMessage.fill(0)
            }
            assertSame("Provider must remain registered at priority 1", provider, Security.getProviders()[0])
        } finally {
            seed.fill(0)
            message.fill(0)
            signature?.fill(0)
        }
    }
}
