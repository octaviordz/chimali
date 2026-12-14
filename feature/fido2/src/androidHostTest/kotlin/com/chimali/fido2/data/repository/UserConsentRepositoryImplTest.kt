package com.chimali.fido2.data.repository

import app.cash.sqldelight.driver.jdbc.sqlite.JdbcSqliteDriver
import com.chimali.core.domain.model.ConsentOperationType
import com.chimali.core.domain.model.UserConsentRecord
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.data.dao.UserConsentRecordDao
import com.chimali.fido2.data.database.Fido2Database
import com.chimali.fido2.data.database.User_consent_record
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import java.nio.ByteBuffer
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.test.runTest

class UserConsentRepositoryImplTest {
    @Test
    fun `record and delete delegate to persistent DAO`() =
        runTest {
            val dao = mockk<UserConsentRecordDao>()
            every { dao.insertConsent(any()) } returns Unit
            every { dao.deleteConsentByRpId(any()) } returns Unit
            val repository = UserConsentRepositoryImpl(dao)
            val consent =
                UserConsentRecord.fromText(
                    id = "consent-write",
                    operationType = ConsentOperationType.REGISTRATION,
                    rpId = "https://example.com",
                )

            assertTrue(repository.recordConsent(consent).isSuccess)
            assertTrue(repository.deleteConsentRecordsByRpId(RpId("https://example.com")).isSuccess)
            verify(exactly = 1) { dao.insertConsent(consent) }
            verify(exactly = 1) { dao.deleteConsentByRpId(RpId("https://example.com")) }
            consent.eraseSensitiveText()
        }

    @Test
    fun `recent consent rows are projected to domain records and RP byte owners are erased`() =
        runTest {
            val rpBytes = "https://example.com".encodeToByteArray()
            val rpIndex = byteArrayOf(1, 2, 3)
            val row =
                User_consent_record(
                    id = "consent-read",
                    created_at = 1_700_000_000_000,
                    timestamp = 1_700_000_000_000,
                    updated_at = 1_700_000_000_000,
                    biometric_used = 1,
                    credential_id = null,
                    device_id = null,
                    ip_address = null,
                    operation_type = ConsentOperationType.REGISTRATION.name,
                    pin_used = 0,
                    rp_id = rpBytes,
                    rp_id_index = rpIndex,
                    user_agent = null,
                )
            val dao = mockk<UserConsentRecordDao>()
            every { dao.getRecentConsent(RpId("https://example.com"), any()) } returns flowOf(listOf(row))
            val repository = UserConsentRepositoryImpl(dao)

            val consent = repository.getConsentRecordsByRpId(RpId("https://example.com")).first().single()
            try {
                assertEquals("consent-read", consent.id)
                assertEquals(ConsentOperationType.REGISTRATION, consent.operationType)
                assertEquals(true, consent.isBiometricUsed)
                assertEquals(false, consent.isPinUsed)
                assertTrue(rpBytes.all { it == 0.toByte() })
                assertTrue(rpIndex.all { it == 0.toByte() })
                verify(exactly = 1) { dao.getRecentConsent(RpId("https://example.com"), Int.MAX_VALUE) }
            } finally {
                consent.eraseSensitiveText()
            }
        }

    @Test
    fun `all consent query does not silently cap results at the presentation default`() =
        runTest {
            val dao = mockk<UserConsentRecordDao>()
            every { dao.getRecentConsent(null, Int.MAX_VALUE) } returns flowOf(emptyList())
            val repository = UserConsentRepositoryImpl(dao)

            assertTrue(repository.getAllConsentRecords().first().isEmpty())
            verify(exactly = 1) { dao.getRecentConsent(null, Int.MAX_VALUE) }
        }

    @Test
    fun `SQLDelight consent persistence query and RP deletion work end to end`() =
        runTest {
            val driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
            Fido2Database.Schema.create(driver)
            val database = Fido2Database(driver)
            val metadata = mockk<CredentialMetadataProtectionService>()
            every { metadata.getRpIdIndex(any()) } answers {
                syntheticLookupToken(firstArg())
            }
            val repository = UserConsentRepositoryImpl(UserConsentRecordDao(database, metadata))
            val rpId = RpId("https://example.com")
            val original =
                UserConsentRecord.fromText(
                    id = "consent-sqldelight",
                    operationType = ConsentOperationType.AUTHENTICATION,
                    rpId = rpId.value,
                    isBiometricUsed = true,
                )
            var projected: UserConsentRecord? = null

            try {
                assertTrue(repository.recordConsent(original).isSuccess)
                val restored = repository.getConsentRecordsByRpId(rpId).first().single()
                projected = restored
                assertEquals(original.id, restored.id)
                assertEquals(original.operationType, restored.operationType)
                assertEquals(true, restored.isBiometricUsed)
                assertTrue(restored.rpIdText.contentEquals(rpId.value))

                assertTrue(repository.deleteConsentRecordsByRpId(rpId).isSuccess)
                assertTrue(repository.getConsentRecordsByRpId(rpId).first().isEmpty())
            } finally {
                original.eraseSensitiveText()
                projected?.eraseSensitiveText()
                driver.close()
            }
        }

    private fun syntheticLookupToken(value: CharSequence): ByteArray {
        var hash = 0
        for (index in 0 until value.length) hash = 31 * hash + value[index].code
        return ByteBuffer.allocate(Int.SIZE_BYTES).putInt(hash).array()
    }
}
