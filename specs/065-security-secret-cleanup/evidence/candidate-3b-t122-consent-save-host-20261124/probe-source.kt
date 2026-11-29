package com.chimali.fido2.data.repository

import android.database.SQLException
import co.touchlab.kermit.Logger
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.model.ConsentOperationType
import com.chimali.core.domain.model.UserConsentRecord
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.domain.time.TimeProvider
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.dao.RelyingPartyDao
import com.chimali.fido2.data.dao.UserConsentRecordDao
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import com.chimali.fido2.testing.CapturedDiagnostics
import io.mockk.every
import io.mockk.mockk
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertIs
import kotlin.test.assertTrue
import kotlinx.coroutines.test.runTest

class CredentialRepositorySaveUserConsentT122ProbeTest {
    @Test
    fun sqlExceptionUsesFixedDiagnosticAndError() = runTest {
        val marker = "SEC065_T122_CONSENT_SQL_FAILURE_20261124"
        val consentDao = mockk<UserConsentRecordDao>()
        every { consentDao.insertConsent(any()) } throws SQLException("private=$marker")
        val repository =
            CredentialRepositoryImpl(
                passkeyCredentialDao = mockk<PasskeyCredentialDao>(relaxed = true),
                relyingPartyDao = mockk<RelyingPartyDao>(relaxed = true),
                userConsentRecordDao = consentDao,
                publicKeyDecoder = mockk<PublicKeyDecoder>(relaxed = true),
                timeProvider = mockk<TimeProvider>(relaxed = true),
                aggregateService = mockk<AggregateService<PasskeyCommand, PasskeyState>>(relaxed = true),
                metadataProtectionService = mockk<CredentialMetadataProtectionService>(relaxed = true),
            )
        val consent =
            UserConsentRecord.create(
                id = "synthetic-consent",
                operationType = ConsentOperationType.REGISTRATION,
                rpId = RpId("https://example.com"),
                credentialId = null,
                isBiometricUsed = false,
                isPinUsed = false,
            )
        val diagnostics = CapturedDiagnostics()
        try {
            val result = repository.saveUserConsent(consent)
            val failure = assertIs<Outcome.Error<*>>(result)
            val error = assertIs<DomainError.DatabaseError>(failure.error)
            assertEquals("Credential storage operation failed", error.message)
            assertEquals(null, error.cause)
            assertEquals(1, diagnostics.size)
            assertTrue(diagnostics.containsMessage("CredentialRepository: Failed to save user consent"))
            diagnostics.assertNoSensitiveValues(marker)
        } finally {
            diagnostics.close()
            consent.eraseSensitiveText()
        }
    }
}
