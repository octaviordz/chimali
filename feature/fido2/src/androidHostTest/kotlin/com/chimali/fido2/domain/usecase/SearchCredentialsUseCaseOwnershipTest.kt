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
import kotlinx.coroutines.awaitCancellation
import kotlinx.coroutines.cancelAndJoin
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.launch
import kotlinx.coroutines.test.runCurrent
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

    @Test
    @OptIn(kotlinx.coroutines.ExperimentalCoroutinesApi::class)
    fun `cancelling search cancels the delegated flow and leaves query erasure to caller`() =
        runTest {
            val marker = "synthetic-cancelled-search-query-owner"
            val query = SensitiveCredentialText.copyOf(marker)
            val repository = mockk<CredentialRepository>()
            var upstreamCancelled = false
            every { repository.searchCredentials(query) } returns
                flow {
                    try {
                        assertTrue(query.contentEquals(marker))
                        awaitCancellation()
                    } finally {
                        upstreamCancelled = true
                    }
                }
            val useCase = SearchCredentialsUseCase(repository)

            val collection = launch { useCase(query).collect() }
            runCurrent()
            collection.cancelAndJoin()

            assertTrue(upstreamCancelled, "cancellation must reach the delegated repository flow")
            assertTrue(query.contentEquals(marker), "the caller retains query-erasure ownership")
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
