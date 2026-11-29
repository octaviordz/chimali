package com.chimali.fido2.util.crypto

import com.chimali.fido2.testing.CapturedDiagnostics
import java.security.Provider
import java.security.Security
import kotlin.test.Test
import kotlin.test.assertNotNull
import kotlin.test.assertTrue

class BouncyCastleLoaderT122ProbeTest {
    @Test
    fun registrationDiagnosticLogsOnlyWhetherProviderWasReplaced() {
        val providersBefore = Security.getProviders().toList()
        val providerMarker = "synthetic-provider-description-marker"
        val syntheticProvider = object : Provider("BC", 1.0, providerMarker) {}
        try {
            Security.removeProvider("BC")
            assertTrue(Security.insertProviderAt(syntheticProvider, 1) > 0)
            CapturedDiagnostics().use { diagnostics ->
                assertNotNull(BouncyCastleLoader.ensureRegistered())
                assertTrue(diagnostics.containsMessage("replacing existing: true"))
                diagnostics.assertNoSensitiveValues(providerMarker)
            }
        } finally {
            Security.removeProvider("BC")
            val priorBc = providersBefore.firstOrNull { it.name == "BC" }
            if (priorBc != null) {
                val priorIndex = providersBefore.indexOf(priorBc) + 1
                Security.insertProviderAt(priorBc, priorIndex)
            }
        }
    }
}

