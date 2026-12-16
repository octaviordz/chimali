package com.chimali.fido2.domain.service.impl

import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.domain.valueobject.UserId
import com.chimali.fido2.data.repository.Fido2RepositoryImpl
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.testing.testCredentialIdFromLabel
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import java.security.KeyPairGenerator
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertSame
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.test.runTest

class Fido2ServiceImplCredentialFlowOwnershipTest {
    @Test
    fun `legacy adapters transfer emitted owner and propagate collector cancellation`() =
        runTest {
            val credential =
                PasskeyCredential.create(
                    id = testCredentialIdFromLabel("legacy-flow-owner"),
                    rpId = RpId("synthetic.example"),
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
            val repository = mockk<CredentialRepository>()
            every { repository.getAllCredentials() } returns
                flow {
                    emit(credential)
                    awaitCancellation()
                }
            val service = Fido2ServiceImpl(Fido2RepositoryImpl(repository), mockk(relaxed = true))

            val cancellation =
                assertFailsWith<CancellationException> {
                    service.getAllCredentials().collect { received ->
                        assertSame(credential, received)
                        received.eraseSensitiveText()
                        throw CancellationException("synthetic-collector-cancellation")
                    }
                }

            assertEquals("synthetic-collector-cancellation", cancellation.message)
            listOf(
                credential.rpId,
                credential.userId,
                credential.userName,
                credential.userDisplayName,
            ).forEach { owner ->
                val characters = owner.copyCharacters()
                try {
                    assertContentEquals(CharArray(characters.size), characters)
                } finally {
                    characters.fill('\u0000')
                }
            }
            verify(exactly = 1) { repository.getAllCredentials() }
        }
}
