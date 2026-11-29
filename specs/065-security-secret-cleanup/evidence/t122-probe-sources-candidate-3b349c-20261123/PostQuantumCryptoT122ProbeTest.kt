package com.chimali.fido2.data.crypto

import com.chimali.fido2.testing.CapturedDiagnostics
import kotlin.test.Test
import kotlin.test.assertFalse
import kotlin.test.assertNotNull
import kotlin.test.assertTrue

class PostQuantumCryptoT122ProbeTest {
    @Test
    fun unavailableProviderFailuresEmitFixedDiagnosticsOnly() {
        val seed = ByteArray(32) { it.toByte() }
        val marker = "synthetic-provider-name-secret-marker"
        try {
            val available = PostQuantumCrypto()
            val pair = assertNotNull(available.generateMlDsaKeyPair(seed))
            val signature = assertNotNull(available.sign(pair.private, "synthetic message".toByteArray()))
            val unavailable = PostQuantumCrypto(marker)
            CapturedDiagnostics().use { diagnostics ->
                assertFalse(unavailable.isMlDsaSupported())
                assertTrue(unavailable.generateMlDsaKeyPair(seed) == null)
                assertTrue(unavailable.sign(pair.private, "synthetic message".toByteArray()) == null)
                assertFalse(unavailable.verify(pair.public, "synthetic message".toByteArray(), signature))
                assertTrue(diagnostics.size >= 4)
                diagnostics.assertNoSensitiveValues(marker)
                assertTrue(diagnostics.containsMessage("ML-DSA-65 provider is unavailable"))
                assertTrue(diagnostics.containsMessage("ML-DSA-65 seed import failed"))
                assertTrue(diagnostics.containsMessage("ML-DSA-65 signing failed"))
                assertTrue(diagnostics.containsMessage("ML-DSA-65 signature verification failed"))
            }
        } finally {
            seed.fill(0)
        }
    }
}
