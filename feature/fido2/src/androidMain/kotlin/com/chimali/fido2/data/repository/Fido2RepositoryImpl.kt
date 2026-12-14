package com.chimali.fido2.data.repository

import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.domain.repository.Fido2Repository
import kotlinx.coroutines.flow.Flow
import org.koin.core.annotation.Single

@Single
class Fido2RepositoryImpl(
    private val credentialRepository: CredentialRepository,
) : Fido2Repository {
    override suspend fun registerCredential(
        rpId: RpId,
        userName: String,
        userDisplayName: String,
    ): Outcome<CredentialId, DomainError> {
        // The legacy endpoint lacks the MakeCredential challenge/options and cannot safely
        // claim registration. Fail closed instead of returning a fabricated credential ID.
        return Outcome.Error(
            DomainError.ValidationError("Credential registration requires a complete MakeCredential request"),
        )
    }

    override fun getAllCredentials(): Flow<PasskeyCredential> = credentialRepository.getAllCredentials()

    override suspend fun deleteCredential(credentialId: CredentialId): Outcome<Unit, DomainError> =
        credentialRepository.deleteCredential(credentialId)
}
