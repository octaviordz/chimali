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
import io.mockk.mockk
import kotlinx.coroutines.test.runTest
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertIs

class UserVerificationConsentPersistenceTest {
    @Test
    fun `consent write is delegated to persistence and only reports success after it succeeds`() = runTest {
        val repository = mockk<UserConsentRepository>()
        val consent = UserConsentRecord.fromText(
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
    fun `consent storage failure is not reported as successful verification`() = runTest {
        val repository = mockk<UserConsentRepository>()
        val consent = UserConsentRecord.fromText(
            id = "consent-2",
            operationType = ConsentOperationType.REGISTRATION,
            rpId = "https://example.com",
        )
        coEvery { repository.recordConsent(consent) } returns Result.failure(IllegalStateException("private failure detail"))
        val service = service(repository)

        try {
            val error = assertIs<Outcome.Error<*>>(service.recordUserConsent(consent))
            assertEquals("Unable to persist user consent", error.error.message)
            coVerify(exactly = 1) { repository.recordConsent(consent) }
        } finally {
            consent.eraseSensitiveText()
        }
    }

    private fun service(repository: UserConsentRepository) =
        UserVerificationServiceImpl(
            biometricManager = mockk<BiometricManager>(),
            keyguardManager = mockk<KeyguardManager>(),
            timeProvider = mockk<TimeProvider>(),
            userConsentRepository = repository,
        )
}
