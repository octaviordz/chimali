package com.chimali.fido2.data.repository

import com.chimali.core.domain.time.TimeProvider
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import com.chimali.fido2.testing.CapturedDiagnostics
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.test.runTest
import kotlin.test.Test
import kotlin.test.assertIs
import kotlin.test.assertTrue

class DestructiveCredentialBatchReaderT122ProbeTest {
    @Test
    fun enumerationFailureEmitsFixedDiagnosticAndError() = runTest {
        val marker = "synthetic-destructive-read-secret-marker"
        val dao = mockk<PasskeyCredentialDao>()
        every { dao.getAllCredentials() } throws android.database.SQLException(marker)
        val reader = DestructiveCredentialBatchReader(
            dao = dao,
            publicKeyDecoder = mockk<PublicKeyDecoder>(),
            timeProvider = mockk<TimeProvider>(),
            metadataProtectionService = mockk<CredentialMetadataProtectionService>(),
            onCredentialHydrated = {},
        )
        CapturedDiagnostics().use { diagnostics ->
            val result = reader.read()
            assertIs<com.chimali.core.common.result.Outcome.Error<*>>(result)
            assertTrue(diagnostics.containsMessage("Failed to enumerate destructive credential batch"))
            diagnostics.assertNoSensitiveValues(marker)
        }
    }
}
