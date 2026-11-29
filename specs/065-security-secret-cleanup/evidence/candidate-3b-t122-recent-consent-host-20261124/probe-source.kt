package com.chimali.fido2.data.repository

import co.touchlab.kermit.Logger
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.dao.RelyingPartyDao
import com.chimali.fido2.data.dao.UserConsentRecordDao
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import com.chimali.fido2.testing.CapturedDiagnostics
import io.mockk.every
import io.mockk.mockk
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue
import kotlinx.coroutines.flow.toList
import kotlinx.coroutines.test.runTest

class CredentialRepositoryGetRecentUserConsentT122ProbeTest {
    @Test
    fun missingConsentRowsUseFixedDiagnosticAndReturnEmptyFlow() = runTest {
        val marker = "SEC065_T122_RECENT_CONSENT_MISSING_20261124"
        val consentDao = mockk<UserConsentRecordDao>()
        every { consentDao.getRecentConsent(any(), any()) } throws NoSuchElementException("private=$marker")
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
        val diagnostics = CapturedDiagnostics()
        try {
            val rows = repository.getRecentUserConsent(RpId("https://example.com"), limit = 1).toList()
            assertTrue(rows.isEmpty())
            assertEquals(1, diagnostics.size)
            assertTrue(diagnostics.containsMessage("CredentialRepository: Failed to get recent user consent"))
            diagnostics.assertNoSensitiveValues(marker)
        } finally {
            diagnostics.close()
        }
    }
}
