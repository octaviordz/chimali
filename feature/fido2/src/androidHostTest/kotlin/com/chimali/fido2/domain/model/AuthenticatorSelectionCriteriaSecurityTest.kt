package com.chimali.fido2.domain.model

import com.chimali.core.common.annotation.Req
import com.chimali.core.domain.valueobject.CredentialId
import java.util.Base64
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertFalse
import kotlin.test.assertTrue

class AuthenticatorSelectionCriteriaSecurityTest {
    @Req("NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `credential descriptor has no legacy hexadecimal projection and redacts its identifier`() {
        val identifierBytes = ByteArray(32) { (it + 33).toByte() }
        try {
            val encodedIdentifier = Base64.getUrlEncoder().withoutPadding().encodeToString(identifierBytes)
            val descriptor = PublicKeyCredentialDescriptor.create(id = CredentialId.fromByteArray(identifierBytes))

            assertFalse(PublicKeyCredentialDescriptor::class.java.declaredMethods.any { it.name == "getIdHex" })
            assertFalse(encodedIdentifier in descriptor.toString())
        } finally {
            identifierBytes.fill(0)
        }
    }

    @Test
    fun `diagnostic summary does not traverse or expose credential identifiers`() {
        val identifierBytes = ByteArray(32) { (it + 1).toByte() }
        try {
            val encodedIdentifier = Base64.getUrlEncoder().withoutPadding().encodeToString(identifierBytes)
            val descriptor = PublicKeyCredentialDescriptor.create(id = CredentialId.fromByteArray(identifierBytes))
            val criteria = AuthenticatorSelectionCriteria.create(allowCredentials = listOf(descriptor))

            assertFalse(encodedIdentifier in criteria.toString())
            assertFalse(encodedIdentifier in criteria.getDescription())
            assertTrue("Allow Credentials: 1 items" in criteria.toString())
        } finally {
            identifierBytes.fill(0)
        }
    }

    @Test
    fun `timeout validation accepts bounds and rejects values outside them`() {
        assertEquals(1L, AuthenticatorSelectionCriteria.create(timeoutSeconds = 1).getSafeTimeoutSeconds())
        assertEquals(300L, AuthenticatorSelectionCriteria.create(timeoutSeconds = 300).getSafeTimeoutSeconds())
        assertEquals(300L, AuthenticatorSelectionCriteria.create().getSafeTimeoutSeconds())

        assertFailsWith<IllegalArgumentException> {
            AuthenticatorSelectionCriteria.create(timeoutSeconds = 0)
        }
        assertFailsWith<IllegalArgumentException> {
            AuthenticatorSelectionCriteria.create(timeoutSeconds = 301)
        }
    }

    @Test
    fun `allow credential list enforces maximum without rendering descriptor contents`() {
        val identifierBytes = ByteArray(16) { (it + 17).toByte() }
        try {
            val descriptor = PublicKeyCredentialDescriptor.create(id = CredentialId.fromByteArray(identifierBytes))
            val maxListCriteria =
                AuthenticatorSelectionCriteria.create(
                    allowCredentials = List(32) { descriptor },
                )
            assertEquals(32, maxListCriteria.allowCredentials?.size)
            assertFailsWith<IllegalArgumentException> {
                AuthenticatorSelectionCriteria.create(allowCredentials = List(33) { descriptor })
            }
        } finally {
            identifierBytes.fill(0)
        }
    }

    @Test
    fun `selection helpers reflect explicit policies only`() {
        val required =
            AuthenticatorSelectionCriteria.create(
                authenticatorAttachment = AuthenticatorAttachment.CROSS_PLATFORM,
                requireResidentKey = ResidentKeyRequirement.REQUIRED,
                userVerification = UserVerificationRequirement.REQUIRED,
            )
        assertTrue(required.requiresResidentKeys())
        assertTrue(required.requiresUserVerification())
        assertTrue(required.allowsCrossPlatform())

        val unspecified = AuthenticatorSelectionCriteria.create()
        assertFalse(unspecified.requiresResidentKeys())
        assertFalse(unspecified.requiresUserVerification())
        assertFalse(unspecified.allowsCrossPlatform())
        assertEquals("No specific criteria", unspecified.getDescription())
    }
}
