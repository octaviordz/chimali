package com.chimali.fido2.data.repository

import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.domain.valueobject.UserId
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.repository.CredentialRepository
import io.mockk.every
import io.mockk.mockk
import java.security.KeyPairGenerator
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertSame
import kotlin.test.assertTrue
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.toList
import kotlinx.coroutines.test.runTest

class Fido2RepositoryImplFlowOwnershipTest {
    @Test
    fun `legacy repository returns the delegated flow instance unchanged`() {
        val source = mockk<CredentialRepository>()
        val delegatedFlow = mockk<Flow<PasskeyCredential>>()
        every { source.getAllCredentials() } returns delegatedFlow
        val repository = Fido2RepositoryImpl(source)

        assertSame(delegatedFlow, repository.getAllCredentials())
    }

    @Test
    fun `legacy repository transfers the emitted owner and propagates collector cancellation`() =
        runTest {
            val credential = syntheticCredential()
            var upstreamFinallyRan = false
            val source = mockk<CredentialRepository>()
            every { source.getAllCredentials() } returns
                flow {
                    try {
                        emit(credential)
                        awaitCancellation()
                    } finally {
                        upstreamFinallyRan = true
                    }
                }
            val repository = Fido2RepositoryImpl(source)

            assertFailsWith<CancellationException> {
                repository.getAllCredentials().collect { received ->
                    assertSame(credential, received)
                    received.eraseSensitiveText()
                    throw CancellationException("synthetic-collector-cancellation")
                }
            }

            assertTrue(upstreamFinallyRan)
            listOf(
                credential.rpId,
                credential.userId,
                credential.userName,
                credential.userDisplayName,
            ).forEach { owner ->
                val chars = owner.copyCharacters()
                try {
                    assertContentEquals(CharArray(chars.size), chars)
                } finally {
                    chars.fill('\u0000')
                }
            }
        }

    @Test
    fun `an empty delegated flow remains empty`() =
        runTest {
            val source = mockk<CredentialRepository>()
            every { source.getAllCredentials() } returns flowOf()

            assertTrue(Fido2RepositoryImpl(source).getAllCredentials().toList().isEmpty())
        }

    private fun syntheticCredential(): PasskeyCredential =
        PasskeyCredential.create(
            id =
                com.chimali.fido2.testing
                    .testCredentialIdFromLabel("legacy-repository-flow-owner"),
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
            aaguid = ByteArray(16) { 4 },
            credentialId = ByteArray(32) { 5 },
            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
        )
}
