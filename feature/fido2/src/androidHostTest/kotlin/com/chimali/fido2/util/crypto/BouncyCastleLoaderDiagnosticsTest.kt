package com.chimali.fido2.util.crypto

import com.chimali.fido2.testing.CapturedDiagnostics
import java.security.Provider
import java.security.Security
import org.bouncycastle.jce.provider.BouncyCastleProvider
import org.junit.jupiter.api.AfterEach
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertNotSame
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

    @Test
    fun `non bundled provider is replaced without logging provider details`() {
        Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
        val providerDescriptionMarker = "synthetic-provider-description-marker"

        @Suppress("DEPRECATION")
        val existingProvider =
            object : Provider(BouncyCastleProvider.PROVIDER_NAME, 1.0, providerDescriptionMarker) {}
        assertTrue(Security.insertProviderAt(existingProvider, 1) > 0)

        val diagnostics = CapturedDiagnostics()
        try {
            val registered = BouncyCastleLoader.ensureRegistered()

            assertNotSame(existingProvider, registered)
            assertSame(registered, Security.getProvider(BouncyCastleProvider.PROVIDER_NAME))
            assertEquals(1, diagnostics.size)
            assertTrue(
                diagnostics.containsMessage("Registering bundled BouncyCastle provider (replacing existing: true)"),
            )
            diagnostics.assertNoSensitiveValues(providerDescriptionMarker)
        } finally {
            diagnostics.close()
        }
    }
}
