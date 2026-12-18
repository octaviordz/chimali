package com.chimali.fido2.domain.repository

import com.chimali.core.domain.model.UserConsentRecord
import com.chimali.core.domain.valueobject.RpId
import kotlinx.coroutines.flow.Flow

/**
 * Persistence boundary for consent records containing relying-party identity data.
 *
 * Ownership contract:
 * - [recordConsent] borrows its argument. The caller retains ownership and remains responsible for erasing it.
 * - Each [UserConsentRecord] emitted from either query is owned by the collector, which must erase its sensitive
 *   text after use. Implementations must emit independently owned records and must not reuse a mutable record
 *   owner across emissions.
 * - If an implementation fails before transferring a projected record to a collector, it remains responsible
 *   for erasing that untransferred record.
 */
interface UserConsentRepository {
    suspend fun recordConsent(consentRecord: UserConsentRecord): Result<Unit>

    fun getConsentRecordsByRpId(rpId: RpId): Flow<List<UserConsentRecord>>

    fun getAllConsentRecords(): Flow<List<UserConsentRecord>>

    suspend fun deleteConsentRecordsByRpId(rpId: RpId): Result<Unit>
}
