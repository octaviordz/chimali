package com.chimali.fido2.domain.model

import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertTrue

class MakeCredentialResultOwnershipTest {
    @Test
    fun `both erase methods clear attestation owners and release credential`() {
        listOf<(MakeCredentialResult) -> Unit>(
            MakeCredentialResult::eraseSensitiveText,
            MakeCredentialResult::eraseSensitiveData,
        ).forEach { erase ->
            val auth = AuthenticatorData.create(
                rpIdHash = ByteArray(32) { 1 },
                flags = byteArrayOf(1),
                aaguid = ByteArray(16) { 2 },
                credentialId = byteArrayOf(3, 4),
                publicKey = byteArrayOf(5, 6),
            )
            val client = ClientData.create(challenge = byteArrayOf(7), origin = "example.com")
            val credential = mockk<PasskeyCredential>()
            every { credential.eraseSensitiveText() } returns Unit
            val result = MakeCredentialResult(AttestationObject.createSelfAttested(auth, client), credential)

            erase(result)

            listOf(auth.rpIdHash, auth.flags, auth.aaguid, auth.credentialId, auth.publicKey, client.challenge)
                .forEach { assertContentEquals(ByteArray(it.size), it) }
            assertTrue(client.originText.all { it == '\u0000' })
            verify(exactly = 1) { credential.eraseSensitiveText() }
        }
    }
}
