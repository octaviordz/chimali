package com.chimali.fido2.data.crypto

import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.fido2.domain.model.GetAssertionOptions
import io.mockk.mockk
import kotlinx.coroutines.test.runTest
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertNull
import org.junit.jupiter.api.Test

class AssertionExtensionOutputProviderTest {
    @Test
    fun extensionKey_is_hmac_secret_literal() {
        assertEquals("hmac-secret", AssertionExtensionOutputProvider.EXTENSION_KEY)
    }

    @Test
    fun `unsupported hmac-secret request produces no authenticator extension output`() =
        runTest {
            val provider = AssertionExtensionOutputProvider()
            val options = mockk<GetAssertionOptions>(relaxed = true)
            val credentialId = CredentialId.fromEncoded("AAAAAAAAAAAAAAAAAAAAAA")

            assertNull(provider.encode(options, credentialId))
        }
}
