package com.chimali.fido2.domain.model

import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.domain.valueobject.UserId
import com.chimali.fido2.testing.testCredentialIdFromLabel
import java.security.KeyPairGenerator
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertSame
import kotlin.test.assertTrue

class MakeCredentialResultOwnershipTest {
    @Test
    fun `both erase methods clear attestation owners and release credential`() {
        listOf<(MakeCredentialResult) -> Unit>(
            MakeCredentialResult::eraseSensitiveText,
            MakeCredentialResult::eraseSensitiveData,
        ).forEach { erase ->
            val auth =
                AuthenticatorData.create(
                    rpIdHash = ByteArray(32) { 1 },
                    flags = byteArrayOf(1),
                    aaguid = ByteArray(16) { 2 },
                    credentialId = byteArrayOf(3, 4),
                    publicKey = byteArrayOf(5, 6),
                )
            val client = ClientData.create(challenge = byteArrayOf(7), origin = "example.com")
            val credential =
                PasskeyCredential.create(
                    id = testCredentialIdFromLabel("synthetic-result"),
                    rpId = RpId("example.com"),
                    userId = UserId("synthetic-user"),
                    userName = "synthetic-name",
                    userDisplayName = "Synthetic User",
                    publicKey =
                        KeyPairGenerator
                            .getInstance("EC")
                            .apply { initialize(256) }
                            .generateKeyPair()
                            .public,
                    aaguid = ByteArray(16) { 2 },
                    credentialId = ByteArray(32) { 3 },
                    derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
                )
            val result = MakeCredentialResult(AttestationObject.createSelfAttested(auth, client), credential)

            erase(result)

            listOf(auth.rpIdHash, auth.flags, auth.aaguid, auth.credentialId, auth.publicKey, client.challenge)
                .forEach { assertContentEquals(ByteArray(it.size), it) }
            assertTrue(client.originText.all { it == '\u0000' })
            assertContentEquals(ByteArray(credential.credentialId.size), credential.credentialId)
            listOf(credential.rpId, credential.userId, credential.userName, credential.userDisplayName)
                .forEach { owner ->
                    val characters = owner.copyCharacters()
                    try {
                        assertContentEquals(CharArray(characters.size), characters)
                    } finally {
                        characters.fill('\u0000')
                    }
                }
        }
    }

    @Test
    fun `failed UI credential copy erases response before propagating failure`() {
        val auth =
            AuthenticatorData.create(
                rpIdHash = ByteArray(32) { 1 },
                flags = byteArrayOf(1),
                aaguid = ByteArray(16) { 2 },
                credentialId = byteArrayOf(3, 4),
                publicKey = byteArrayOf(5, 6),
            )
        val client = ClientData.create(challenge = byteArrayOf(7), origin = "example.com")
        val credential =
            PasskeyCredential.create(
                id = testCredentialIdFromLabel("synthetic-copy-failure"),
                rpId = RpId("example.com"),
                userId = UserId("synthetic-user"),
                userName = "synthetic-name",
                userDisplayName = "Synthetic User",
                publicKey =
                    KeyPairGenerator
                        .getInstance("EC")
                        .apply { initialize(256) }
                        .generateKeyPair()
                        .public,
                aaguid = ByteArray(16) { 8 },
                credentialId = ByteArray(32) { 9 },
                derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
            )
        val result = MakeCredentialResult(AttestationObject.createSelfAttested(auth, client), credential)
        val failure = IllegalStateException("synthetic UI-copy interruption")

        val thrown =
            assertFailsWith<IllegalStateException> {
                result.copyCredentialForUiOrEraseResult { throw failure }
            }

        assertSame(failure, thrown)
        listOf(auth.rpIdHash, auth.flags, auth.aaguid, auth.credentialId, auth.publicKey, client.challenge)
            .forEach { assertContentEquals(ByteArray(it.size), it) }
        assertTrue(client.originText.all { it == '\u0000' })
        assertContentEquals(ByteArray(credential.credentialId.size), credential.credentialId)
        listOf(credential.rpId, credential.userId, credential.userName, credential.userDisplayName)
            .forEach { owner ->
                val characters = owner.copyCharacters()
                try {
                    assertContentEquals(CharArray(characters.size), characters)
                } finally {
                    characters.fill('\u0000')
                }
            }
    }
}
