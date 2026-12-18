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
import io.mockk.mockkObject
import io.mockk.unmockkObject
import io.mockk.verify
import java.nio.ByteBuffer
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertSame
import kotlin.test.assertTrue
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.toList
import kotlinx.coroutines.test.runTest

class UserConsentRepositoryImplTest {
    @Test
    fun `consent query and deletion propagate cancellation`() =
        runTest {
            val dao = mockk<UserConsentRecordDao>()
            val queryCancellation = CancellationException("synthetic query cancellation")
            val deleteCancellation = CancellationException("synthetic delete cancellation")
            every { dao.getRecentConsent(any(), any()) } returns flow { throw queryCancellation }
            every { dao.deleteConsentByRpId(any()) } throws deleteCancellation
            val repository = UserConsentRepositoryImpl(dao)

            val queryFailure = assertFailsWith<CancellationException> { repository.getAllConsentRecords().first() }
            val deleteFailure =
                assertFailsWith<CancellationException> {
                    repository.deleteConsentRecordsByRpId(RpId("example.com"))
                }

            assertSame(queryCancellation, queryFailure)
            assertSame(deleteCancellation, deleteFailure)
            verify(exactly = 1) { dao.deleteConsentByRpId(RpId("example.com")) }
        }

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
            assertTrue(consent.rpIdText.contentEquals("https://example.com"))
            assertTrue(repository.deleteConsentRecordsByRpId(RpId("https://example.com")).isSuccess)
            verify(exactly = 1) { dao.insertConsent(consent) }
            verify(exactly = 1) { dao.deleteConsentByRpId(RpId("https://example.com")) }
            consent.eraseSensitiveText()
        }

    @Test
    fun `failed consent persistence leaves the borrowed input owner with its caller`() =
        runTest {
            val dao = mockk<UserConsentRecordDao>()
            every { dao.insertConsent(any()) } throws IllegalStateException("synthetic persistence failure")
            val repository = UserConsentRepositoryImpl(dao)
            val consent =
                UserConsentRecord.fromText(
                    id = "consent-borrowed-failure",
                    operationType = ConsentOperationType.REGISTRATION,
                    rpId = "https://borrowed.example",
                )
            val originalOwner = consent.rpIdText

            try {
                assertTrue(repository.recordConsent(consent).isFailure)
                assertSame(consent.rpIdText, originalOwner)
                assertTrue(originalOwner.contentEquals("https://borrowed.example"))
            } finally {
                consent.eraseSensitiveText()
            }
        }

    @Test
    fun `query emissions transfer independent caller-owned consent records`() =
        runTest {
            val firstRp = "https://first.example".encodeToByteArray()
            val firstIndex = byteArrayOf(1, 2, 3)
            val secondRp = "https://second.example".encodeToByteArray()
            val secondIndex = byteArrayOf(4, 5, 6)
            val rows =
                listOf(
                    consentRow("first-emission", firstRp, firstIndex),
                    consentRow("second-emission", secondRp, secondIndex),
                )
            val dao = mockk<UserConsentRecordDao>()
            every { dao.getRecentConsent(null, any()) } returns flowOf(listOf(rows[0]), listOf(rows[1]))
            val repository = UserConsentRepositoryImpl(dao)
            val batches = repository.getAllConsentRecords().toList()
            val records = batches.map { it.single() }
            val first = records[0]
            val second = records[1]

            try {
                assertTrue(first !== second)
                assertTrue(first.rpIdText !== second.rpIdText)
                assertTrue(first.rpIdText.contentEquals("https://first.example"))
                assertTrue(second.rpIdText.contentEquals("https://second.example"))

                first.eraseSensitiveText()

                assertTrue(first.rpIdText.all { it == '\u0000' })
                assertTrue(second.rpIdText.contentEquals("https://second.example"))
                assertTrue(firstRp.all { it == 0.toByte() })
                assertTrue(firstIndex.all { it == 0.toByte() })
                assertTrue(secondRp.all { it == 0.toByte() })
                assertTrue(secondIndex.all { it == 0.toByte() })
            } finally {
                records.forEach(UserConsentRecord::eraseSensitiveText)
            }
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
    fun `malformed UTF-8 fails projection and erases every DAO-owned RP buffer`() =
        runTest {
            val malformedRp = byteArrayOf(0xC3.toByte(), 0x28)
            val malformedIndex = byteArrayOf(4, 5, 6)
            val row = consentRow("malformed-utf8", malformedRp, malformedIndex)
            val dao = mockk<UserConsentRecordDao>()
            every { dao.getRecentConsent(null, any()) } returns flowOf(listOf(row))
            val repository = UserConsentRepositoryImpl(dao)

            assertFailsWith<java.nio.charset.CharacterCodingException> {
                repository.getAllConsentRecords().first()
            }

            assertTrue(malformedRp.all { it == 0.toByte() })
            assertTrue(malformedIndex.all { it == 0.toByte() })
        }

    @Test
    fun `later row projection failure erases earlier DAO buffers and rejects partial batch`() =
        runTest {
            val firstRp = "https://first.example".encodeToByteArray()
            val firstIndex = byteArrayOf(1, 2, 3)
            val secondRp = "https://second.example".encodeToByteArray()
            val secondIndex = byteArrayOf(4, 5, 6)
            val rows =
                listOf(
                    consentRow("first-row", firstRp, firstIndex),
                    consentRow("invalid-operation", secondRp, secondIndex, operationType = "NOT_A_CONSENT_OPERATION"),
                )
            val dao = mockk<UserConsentRecordDao>()
            every { dao.getRecentConsent(null, any()) } returns flowOf(rows)
            val repository = UserConsentRepositoryImpl(dao)
            val projectedRecords = mutableListOf<UserConsentRecord>()

            mockkObject(UserConsentRecord.Companion)
            try {
                every {
                    UserConsentRecord.fromText(
                        id = any(),
                        operationType = any(),
                        rpId = any(),
                        credentialId = null,
                        timestamp = any(),
                        isBiometricUsed = any(),
                        isPinUsed = any(),
                    )
                } answers {
                    callOriginal().also(projectedRecords::add)
                }

                assertFailsWith<IllegalArgumentException> {
                    repository.getAllConsentRecords().first()
                }
            } finally {
                unmockkObject(UserConsentRecord.Companion)
            }

            assertEquals(1, projectedRecords.size)
            assertTrue(projectedRecords.single().rpIdText.all { it == '\u0000' })
            assertTrue(firstRp.all { it == 0.toByte() })
            assertTrue(firstIndex.all { it == 0.toByte() })
            assertTrue(secondRp.all { it == 0.toByte() })
            assertTrue(secondIndex.all { it == 0.toByte() })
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

    private fun consentRow(
        id: String,
        rpId: ByteArray,
        rpIdIndex: ByteArray,
        operationType: String = ConsentOperationType.REGISTRATION.name,
    ): User_consent_record =
        User_consent_record(
            id = id,
            created_at = 1_700_000_000_000,
            timestamp = 1_700_000_000_000,
            updated_at = 1_700_000_000_000,
            biometric_used = 0,
            credential_id = null,
            device_id = null,
            ip_address = null,
            operation_type = operationType,
            pin_used = 0,
            rp_id = rpId,
            rp_id_index = rpIdIndex,
            user_agent = null,
        )
}
