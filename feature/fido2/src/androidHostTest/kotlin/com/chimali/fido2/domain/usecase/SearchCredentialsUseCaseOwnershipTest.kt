package com.chimali.fido2.domain.usecase

import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.model.SensitiveCredentialText
import com.chimali.fido2.domain.repository.CredentialRepository
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertSame
import kotlin.test.assertTrue
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.test.runTest

class SearchCredentialsUseCaseOwnershipTest {
    @Test
    fun `search use case borrows the caller query through collection`() =
        runTest {
            val marker = "synthetic-search-query-owner"
            val query = SensitiveCredentialText.copyOf(marker)
            val credential = mockk<PasskeyCredential>()
            val repository = mockk<CredentialRepository>()
            every { repository.searchCredentials(query) } returns
                flow {
                    assertTrue(query.contentEquals(marker))
                    emit(credential)
                }
            val useCase = SearchCredentialsUseCase(repository)
            var emitted: PasskeyCredential? = null

            useCase(query).collect { emitted = it }

            assertSame(credential, emitted)
            assertTrue(query.contentEquals(marker), "use case must leave query erasure to its caller")
            verify(exactly = 1) { repository.searchCredentials(query) }

            query.erase()
            val erasedCopy = query.copyCharacters()
            try {
                assertContentEquals(CharArray(erasedCopy.size), erasedCopy)
            } finally {
                erasedCopy.fill('\u0000')
            }
        }
}
