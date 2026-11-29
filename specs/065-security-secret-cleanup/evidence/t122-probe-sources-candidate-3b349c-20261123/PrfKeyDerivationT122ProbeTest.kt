package com.chimali.fido2.data.crypto

import com.chimali.fido2.domain.model.PrfExtensionInput
import com.chimali.fido2.testing.CapturedDiagnostics
import io.mockk.coEvery
import io.mockk.mockk
import kotlinx.coroutines.test.runTest
import kotlin.test.Test
import kotlin.test.assertNotNull
import kotlin.test.assertTrue

class PrfKeyDerivationT122ProbeTest {
    @Test
    fun derivedOutputDiagnosticsAreFixedAndOmitCredentialIdentifiers() = runTest {
        val marker = "synthetic-prf-credential-identifier-marker"
        val salt = ByteArray(32) { 0x31 }
        val hmac = mockk<HmacSecretProcessor>()
        coEvery { hmac.process(marker, salt) } returns ByteArray(32) { 0x52 }
        val service = PrfKeyDerivation(hmac)
        CapturedDiagnostics().use { diagnostics ->
            assertNotNull(service.derive(salt, marker))
            assertNotNull(service.deriveAll(PrfExtensionInput.single(salt), marker))
            assertTrue(diagnostics.size >= 2)
            assertTrue(diagnostics.containsMessage("PRF output derived"))
            diagnostics.assertNoSensitiveValues(marker)
        }
        salt.fill(0)
    }
}
