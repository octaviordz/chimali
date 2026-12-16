package com.chimali.fido2.ctap2

import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.domain.usecase.ResetAuthenticatorUseCase
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.mockk
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertSame
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.test.runTest

class Ctap2ResetAuthenticatorHandlerTest {
    private val repository = mockk<CredentialRepository>()
    private val handler = Ctap2ResetAuthenticatorHandler(ResetAuthenticatorUseCase(repository))

    @Test
    fun `success and repository failure map to CTAP status bytes`() =
        runTest {
            coEvery { repository.resetAuthenticator() } returnsMany
                listOf(Outcome.Success(Unit), Outcome.Error(DomainError.UnknownError("synthetic failure", null)))

            assertContentEquals(byteArrayOf(0x00), handler.handle(byteArrayOf()))
            assertContentEquals(byteArrayOf(0x17), handler.handle(byteArrayOf()))
            coVerify(exactly = 2) { repository.resetAuthenticator() }
        }

    @Test
    fun `cancellation propagates from the repository`() =
        runTest {
            val cancellation = CancellationException("synthetic cancellation")
            coEvery { repository.resetAuthenticator() } throws cancellation

            val thrown = assertFailsWith<CancellationException> { handler.handle(byteArrayOf()) }

            assertSame(cancellation, thrown)
            coVerify(exactly = 1) { repository.resetAuthenticator() }
        }
}
