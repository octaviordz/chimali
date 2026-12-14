package com.chimali.fido2.data.repository

import com.chimali.core.domain.model.ConsentOperationType
import com.chimali.core.domain.model.UserConsentRecord
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.data.dao.UserConsentRecordDao
import com.chimali.fido2.data.database.User_consent_record
import com.chimali.fido2.domain.repository.UserConsentRepository
import java.nio.ByteBuffer
import java.nio.CharBuffer
import java.nio.charset.CodingErrorAction
import java.nio.charset.StandardCharsets
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import kotlinx.datetime.Instant
import org.koin.core.annotation.Single

/** SQLDelight-backed consent storage. Temporary RP plaintext buffers are erased after projection. */
@Single
class UserConsentRepositoryImpl(
    private val userConsentRecordDao: UserConsentRecordDao,
) : UserConsentRepository {
    override suspend fun recordConsent(consentRecord: UserConsentRecord): Result<Unit> =
        persist { userConsentRecordDao.insertConsent(consentRecord) }

    override fun getConsentRecordsByRpId(rpId: RpId): Flow<List<UserConsentRecord>> =
        userConsentRecordDao.getRecentConsent(rpId, QUERY_LIMIT).map(::toDomainRecords)

    override fun getAllConsentRecords(): Flow<List<UserConsentRecord>> =
        userConsentRecordDao.getRecentConsent(null, QUERY_LIMIT).map(::toDomainRecords)

    override suspend fun deleteConsentRecordsByRpId(rpId: RpId): Result<Unit> =
        persist { userConsentRecordDao.deleteConsentByRpId(rpId) }

    private fun toDomainRecords(rows: List<User_consent_record>): List<UserConsentRecord> {
        val records = mutableListOf<UserConsentRecord>()
        var projectionComplete = false
        try {
            rows.forEach { row ->
                var chars: CharArray? = null
                try {
                    chars = decodeUtf8(row.rp_id)
                    records +=
                        UserConsentRecord.fromText(
                            id = row.id,
                            operationType = ConsentOperationType.valueOf(row.operation_type),
                            rpId = CharBuffer.wrap(checkNotNull(chars)),
                            credentialId = row.credential_id?.let(CredentialId::fromEncoded),
                            timestamp = Instant.fromEpochMilliseconds(row.timestamp),
                            isBiometricUsed = row.biometric_used != 0L,
                            isPinUsed = row.pin_used != 0L,
                        )
                } finally {
                    chars?.fill('\u0000')
                }
            }
            projectionComplete = true
            return records
        } finally {
            if (!projectionComplete) records.forEach(UserConsentRecord::eraseSensitiveText)
            rows.forEach { row ->
                row.rp_id.fill(0)
                row.rp_id_index?.fill(0)
            }
        }
    }

    private suspend fun persist(operation: () -> Unit): Result<Unit> =
        try {
            operation()
            Result.success(Unit)
        } catch (cancelled: CancellationException) {
            throw cancelled
        } catch (_: Exception) {
            Result.failure(IllegalStateException("Consent persistence failed"))
        }

    private fun decodeUtf8(bytes: ByteArray): CharArray {
        val decoder =
            StandardCharsets.UTF_8
                .newDecoder()
                .onMalformedInput(CodingErrorAction.REPORT)
                .onUnmappableCharacter(CodingErrorAction.REPORT)
        val output = CharBuffer.allocate(bytes.size)
        try {
            decoder.decode(ByteBuffer.wrap(bytes), output, true).throwOnError()
            decoder.flush(output).throwOnError()
            return output.array().copyOf(output.position())
        } finally {
            output.array().fill('\u0000')
        }
    }

    private fun java.nio.charset.CoderResult.throwOnError() {
        if (isError) throwException()
        check(isUnderflow) { "Consent RP ID exceeded the bounded decoding buffer" }
    }

    private companion object {
        // Repository methods expose all matching rows; callers such as statistics and time-range queries
        // intentionally request more than the service's usual 50-row presentation limit.
        const val QUERY_LIMIT = Int.MAX_VALUE
    }
}
