package com.chimali.security

import android.content.pm.ApplicationInfo
import android.database.SQLException
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.model.UserConsentRecord
import com.chimali.core.domain.time.TimeProvider
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.dao.RelyingPartyDao
import com.chimali.fido2.data.dao.UserConsentRecordDao
import com.chimali.fido2.data.repository.CredentialRepositoryImpl
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import io.mockk.every
import io.mockk.mockk
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CredentialRepositoryConsentReleaseT122ProbeTest {
    @Test
    fun sqlExceptionUsesFixedDiagnosticAndErrorInConfiguredReleaseWriter() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val marker = "SEC065_T122_CONSENT_SQL_RELEASE_20261124"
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
        val consent = mockk<UserConsentRecord>(relaxed = true)

        val result = repository.saveUserConsent(consent)
        assertTrue("SQL failure returns an error", result is Outcome.Error<*>)
        val error = (result as Outcome.Error<*>).error as DomainError.DatabaseError
        assertEquals("Credential storage operation failed", error.message)
        assertEquals(null, error.cause)

        val output = File(context.filesDir, "logs/fido2_crash_log.txt").readText()
        assertTrue("Configured release writer emits fixed consent diagnostic", output.contains("CredentialRepository: Failed to save user consent"))
        assertFalse("Configured release writer omits exception marker", output.contains(marker))
        assertFalse("Configured release writer omits SQL detail", output.contains("private="))
    }
}
