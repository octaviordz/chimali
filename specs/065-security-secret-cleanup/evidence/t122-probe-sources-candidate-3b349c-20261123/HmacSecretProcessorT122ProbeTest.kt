package com.chimali.fido2.data.crypto

import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.testing.CapturedDiagnostics
import io.mockk.coEvery
import io.mockk.mockk
import java.util.Base64
import java.util.HexFormat
import kotlin.test.Test
import kotlin.test.assertNotNull
import kotlinx.coroutines.test.runTest

class HmacSecretProcessorT122ProbeTest {
    @Test
    fun successDiagnosticContainsOnlyOutputLength() =
        runTest {
            val provider = mockk<MasterSeedProvider>()
            coEvery {
                provider.withSessionOwner(any(), any(), any<suspend (Long) -> ByteArray?>())
            } coAnswers {
                thirdArg<suspend (Long) -> ByteArray?>().invoke(1L)
            }
            val rootCopy = ByteArray(32) { (it + 21).toByte() }
            val rootHex = HexFormat.of().formatHex(rootCopy)
            coEvery { provider.getMasterSeed() } returns rootCopy

            val credentialId = "SEC065_T122_SYNTHETIC_CREDENTIAL_IDENTIFIER"
            val salt = ByteArray(32) { (it + 41).toByte() }
            val saltHex = HexFormat.of().formatHex(salt)
            val saltBase64 = Base64.getEncoder().encodeToString(salt)
            val diagnostics = CapturedDiagnostics()
            var output: ByteArray? = null
            try {
                output = HmacSecretProcessor(provider).process(credentialId, salt)
                val actualOutput = assertNotNull(output)
                diagnostics.assertNoSensitiveValues(
                    credentialId,
                    rootHex,
                    saltHex,
                    saltBase64,
                    HexFormat.of().formatHex(actualOutput),
                    Base64.getEncoder().encodeToString(actualOutput),
                )
                kotlin.test.assertTrue(diagnostics.containsMessage("hmac-secret: computed output (32 bytes)"))
            } finally {
                output?.fill(0)
                salt.fill(0)
                diagnostics.close()
            }
        }
}
