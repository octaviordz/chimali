package com.chimali.fido2.domain.repository

import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.domain.model.PasskeyCredential
import kotlinx.coroutines.flow.Flow

interface Fido2Repository {
    suspend fun registerCredential(
        rpId: RpId,
        userName: String,
        userDisplayName: String,
    ): Outcome<CredentialId, DomainError>

    /**
     * Emits caller-owned mutable credentials. The collector must erase each credential after its
     * final borrower completes. If downstream rejects an emission, the producer retains cleanup
     * responsibility for that rejected value; cancellation of collection is propagated.
     */
    fun getAllCredentials(): Flow<PasskeyCredential>

    suspend fun deleteCredential(credentialId: CredentialId): Outcome<Unit, DomainError>
}
