package com.chimali.fido2.util.crypto

import com.chimali.fido2.testing.CapturedDiagnostics
import java.security.Security
import org.bouncycastle.jce.provider.BouncyCastleProvider
import org.junit.jupiter.api.AfterEach
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertSame
import org.junit.jupiter.api.Assertions.assertTrue
import org.junit.jupiter.api.Test

class BouncyCastleLoaderDiagnosticsTest {
    private val originalProvider = Security.getProvider(BouncyCastleProvider.PROVIDER_NAME)

    @AfterEach
    fun restoreProvider() {
        Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
        originalProvider?.let { Security.insertProviderAt(it, 1) }
    }

    @Test
    fun `bundled provider already registered returns it without replacement diagnostic`() {
        Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
        val bundledProvider = BouncyCastleProvider()
        Security.insertProviderAt(bundledProvider, 1)

        val diagnostics = CapturedDiagnostics()
        try {
            assertSame(bundledProvider, BouncyCastleLoader.ensureRegistered())
            assertEquals(0, diagnostics.size)
        } finally {
            diagnostics.close()
        }
    }

    @Test
    fun `absent provider registers bundled provider and emits bounded diagnostic`() {
        Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)

        val diagnostics = CapturedDiagnostics()
        try {
            val registered = BouncyCastleLoader.ensureRegistered()

            assertSame(registered, Security.getProvider(BouncyCastleProvider.PROVIDER_NAME))
            assertEquals(1, diagnostics.size)
            assertTrue(
                diagnostics.containsMessage("Registering bundled BouncyCastle provider (replacing existing: false)"),
            )
        } finally {
            diagnostics.close()
        }
    }
}
