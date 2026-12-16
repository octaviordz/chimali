package com.chimali.fido2.domain.model

import com.chimali.core.domain.valueobject.CredentialId
import kotlin.test.Test
import kotlin.test.assertFalse
import kotlin.test.assertTrue

/** Proves credential-ID representations never disclose the encoded identifier. */
class CredentialIdRepresentationPrivacyTest {
    @Test
    fun `credential id toString redacts the encoded identifier`() {
        val id = CredentialId.generate()
        val rendered = id.toString()

        assertFalse(rendered.contains(id.encoded), "toString leaked encoded credential ID")
        assertTrue(rendered.contains("redacted"), "toString must mark the value as redacted")
    }

    @Test
    fun `descriptor toString and validation errors do not disclose the credential id`() {
        val id = CredentialId.generate()
        val descriptor =
            PublicKeyCredentialDescriptor.create(
                id = id,
                transports = listOf(AuthenticatorTransport.BLE),
            )

        val rendered = descriptor.toString()
        assertFalse(rendered.contains(id.encoded), "descriptor toString leaked encoded credential ID")
        assertFalse(
            PublicKeyCredentialDescriptor
                .create(id = id)
                .toString()
                .contains(id.toByteArray().joinToString("") { "%02x".format(it) }),
            "descriptor toString leaked raw credential bytes",
        )

        val invalid =
            runCatching {
                CredentialId.fromEncoded("!!!not-base64!!!")
            }.exceptionOrNull()
        assertTrue(invalid is IllegalArgumentException)
        assertFalse(
            invalid?.message.orEmpty().contains("!!!not-base64!!!"),
            "validation error echoed raw credential input",
        )
    }
}
