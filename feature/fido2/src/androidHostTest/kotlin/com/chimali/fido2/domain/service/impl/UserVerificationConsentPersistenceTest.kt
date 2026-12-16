package com.chimali.fido2.domain.service.impl

import android.app.KeyguardManager
import androidx.biometric.BiometricManager
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.ConsentOperationType
import com.chimali.core.domain.model.UserConsentRecord
import com.chimali.core.domain.time.TimeProvider
import com.chimali.fido2.domain.repository.UserConsentRepository
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.every
import io.mockk.mockk
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertIs
import kotlin.test.assertSame
import kotlin.test.assertTrue
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.test.runTest

class UserVerificationConsentPersistenceTest {
    @Test
    fun `cancellation after one transfer erases current and pending consent owners`() =
        runTest {
            val repository = mockk<UserConsentRepository>()
            val records = listOf(consent("transferred"), consent("cancelled"), consent("pending"))
            every { repository.getAllConsentRecords() } returns flowOf(records)
            val cancellation = CancellationException("synthetic collector cancellation")
            var transferred: UserConsentRecord? = null

            try {
                val failure =
                    assertFailsWith<CancellationException> {
                        service(repository).getRecentConsentRecords(rpId = null, limit = 3).collect { record ->
                            if (transferred != null) throw cancellation
                            transferred = record
                        }
                    }

                assertSame(cancellation, failure)
                assertSame(records.first(), transferred)
                assertTrue(records.first().rpIdText.any { it != '\u0000' })
                records.drop(1).forEach { record ->
                    assertTrue(record.rpIdText.all { it == '\u0000' }, record.id)
                }
            } finally {
                records.forEach(UserConsentRecord::eraseSensitiveText)
            }
        }

    @Test
    fun `consent write is delegated to persistence and only reports success after it succeeds`() =
        runTest {
            val repository = mockk<UserConsentRepository>()
            val consent =
                UserConsentRecord.fromText(
                    id = "consent-1",
                    operationType = ConsentOperationType.REGISTRATION,
                    rpId = "https://example.com",
                )
            coEvery { repository.recordConsent(consent) } returns Result.success(Unit)
            val service = service(repository)

            try {
                assertIs<Outcome.Success<Unit>>(service.recordUserConsent(consent))
                coVerify(exactly = 1) { repository.recordConsent(consent) }
            } finally {
                consent.eraseSensitiveText()
            }
        }

    @Test
    fun `consent storage failure is not reported as successful verification`() =
        runTest {
            val repository = mockk<UserConsentRepository>()
            val consent =
                UserConsentRecord.fromText(
                    id = "consent-2",
                    operationType = ConsentOperationType.REGISTRATION,
                    rpId = "https://example.com",
                )
            coEvery { repository.recordConsent(consent) } returns
                Result.failure(IllegalStateException("private failure detail"))
            val service = service(repository)

            try {
                val error = assertIs<Outcome.Error<*>>(service.recordUserConsent(consent))
                assertEquals("Unable to persist user consent", error.error.message)
                coVerify(exactly = 1) { repository.recordConsent(consent) }
            } finally {
                consent.eraseSensitiveText()
            }
        }

    @Test
    fun `failed downstream emission erases current and untransferred consent owners`() =
        runTest {
            val repository = mockk<UserConsentRepository>()
            val records =
                listOf(
                    consent("consent-3"),
                    consent("consent-4"),
                )
            every { repository.getAllConsentRecords() } returns flowOf(records)
            val service = service(repository)

            assertFailsWith<IllegalStateException> {
                service.getRecentConsentRecords(rpId = null, limit = 2).collect {
                    throw IllegalStateException("collector stopped")
                }
            }

            records.forEach { record ->
                assertTrue((0 until record.rpIdText.length).all { record.rpIdText[it] == '\u0000' }, record.id)
            }
        }

    @Test
    fun `requested result limit transfers only requested records and erases the remainder`() =
        runTest {
            val repository = mockk<UserConsentRepository>()
            val records = listOf(consent("consent-5"), consent("consent-6"), consent("consent-7"))
            every { repository.getAllConsentRecords() } returns flowOf(records)
            val service = service(repository)
            val emitted = mutableListOf<UserConsentRecord>()

            service.getRecentConsentRecords(rpId = null, limit = 1).collect { emitted.add(it) }

            assertEquals(1, emitted.size)
            assertTrue(emitted.single() === records.first())
            records.drop(1).forEach { record ->
                assertTrue((0 until record.rpIdText.length).all { record.rpIdText[it] == '\u0000' }, record.id)
            }
            emitted.forEach(UserConsentRecord::eraseSensitiveText)
        }

    private fun consent(id: String) =
        UserConsentRecord.fromText(
            id = id,
            operationType = ConsentOperationType.REGISTRATION,
            rpId = "https://example.com",
        )

    private fun service(repository: UserConsentRepository) =
        UserVerificationServiceImpl(
            biometricManager = mockk<BiometricManager>(),
            keyguardManager = mockk<KeyguardManager>(),
            timeProvider = mockk<TimeProvider>(),
            userConsentRepository = repository,
        )
}
