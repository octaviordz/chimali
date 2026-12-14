package com.chimali.fido2.data.repository

import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.domain.repository.CredentialRepository
import io.mockk.mockk
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertIs
import kotlinx.coroutines.test.runTest

class Fido2RepositoryImplRegistrationTest {
    @Test
    fun `legacy registration fails instead of returning a fabricated credential id`() =
        runTest {
            val repository = Fido2RepositoryImpl(mockk<CredentialRepository>(relaxed = true))

            val result = repository.registerCredential(RpId("example.com"), "user", "User")

            val error = assertIs<Outcome.Error<DomainError>>(result)
            assertEquals(
                "Credential registration requires a complete MakeCredential request",
                error.error.message,
            )
        }
}
