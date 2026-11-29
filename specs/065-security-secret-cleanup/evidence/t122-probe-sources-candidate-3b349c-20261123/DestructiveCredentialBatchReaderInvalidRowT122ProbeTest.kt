package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.time.TimeProvider
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.database.Passkey_credential
import com.chimali.fido2.data.repository.DestructiveCredentialBatchReader
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class DestructiveCredentialBatchReaderInvalidRowT122ProbeTest {
    @Test
    fun invalidRowUsesConfiguredLogcatAndErasesSyntheticRowText() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "synthetic-t122-invalid-row-rp-marker"
        val rp = marker.encodeToByteArray()
        val user = "synthetic-t122-invalid-row-user".encodeToByteArray()
        val row = Passkey_credential(
            id = "invalid-credential-id",
            created_at = 1L,
            last_used_at = 1L,
            updated_at = 1L,
            aaguid = "invalid",
            cose_algorithm = -7L,
            credential_id = "also-invalid",
            cred_protect_policy = 1L,
            derivation_profile = "P256",
            label = null,
            public_key = "invalid",
            rp_id = rp,
            rp_name = "synthetic-t122-rp-name".encodeToByteArray(),
            sign_count = 0L,
            user_display_name = "synthetic-t122-display".encodeToByteArray(),
            user_id = user,
            user_id_index = byteArrayOf(2),
            user_name = "synthetic-t122-username".encodeToByteArray(),
            rp_id_index = byteArrayOf(1),
            encrypted_metadata = byteArrayOf(3),
        )
        val dao = mockk<PasskeyCredentialDao>()
        every { dao.getAllCredentials() } returns flowOf(listOf(row))
        val reader = DestructiveCredentialBatchReader(
            dao = dao,
            publicKeyDecoder = mockk<PublicKeyDecoder>(),
            timeProvider = mockk<TimeProvider>(),
            metadataProtectionService = mockk<CredentialMetadataProtectionService>(),
            onCredentialHydrated = {},
        )
        try {
            val before = readLogcat(instrumentation)
            val result = runBlocking { reader.read() }
            assertTrue(result is Outcome.Error)
            assertTrue((result as Outcome.Error).error is DomainError.ValidationError)
            assertEquals("Credential storage contains invalid records", (result as Outcome.Error).error.message)
            assertTrue(rp.all { it == 0.toByte() })
            assertTrue(user.all { it == 0.toByte() })
            val expected = "CredentialRepository: Invalid record in destructive credential batch"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("Invalid-row diagnostic must reach process Logcat", lines.any { it.contains(expected) })
            assertFalse("Synthetic row details must not reach process Logcat", lines.any { it.contains(marker) || it.contains("synthetic-t122-invalid-row-user") })
            assertFalse("Diagnostic must be new to this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}