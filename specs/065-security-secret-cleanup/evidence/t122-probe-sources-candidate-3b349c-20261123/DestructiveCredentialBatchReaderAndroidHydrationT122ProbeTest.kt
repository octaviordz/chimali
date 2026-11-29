package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.database.Passkey_credential
import com.chimali.fido2.data.repository.DestructiveCredentialBatchReader
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.util.Base64

class DestructiveCredentialBatchReaderAndroidHydrationT122ProbeTest {
    @Test
    fun androidSqlFailureDuringHydrationUsesConfiguredLogcatAndErasesRowBuffers() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "synthetic-t122-android-hydration-sql-detail"
        val id = CredentialId.fromByteArray(ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { (it + 1).toByte() })
        val rp = "synthetic-android-hydration-rp.example".encodeToByteArray()
        val user = "synthetic-android-hydration-user".encodeToByteArray()
        val row = Passkey_credential(
            id = id.encoded,
            created_at = 1L,
            last_used_at = 1L,
            updated_at = 1L,
            aaguid = Base64.getEncoder().encodeToString(ByteArray(16)),
            cose_algorithm = -7L,
            credential_id = Base64.getUrlEncoder().withoutPadding().encodeToString(id.toByteArray()),
            cred_protect_policy = 1L,
            derivation_profile = CredentialKeyDescriptor.P256_PROFILE,
            label = null,
            public_key = Base64.getEncoder().encodeToString(byteArrayOf(1)),
            rp_id = rp,
            rp_name = "synthetic-android-rp-name".encodeToByteArray(),
            sign_count = 0L,
            user_display_name = "synthetic-android-display".encodeToByteArray(),
            user_id = user,
            user_id_index = byteArrayOf(2),
            user_name = "synthetic-android-username".encodeToByteArray(),
            rp_id_index = byteArrayOf(1),
            encrypted_metadata = null,
        )
        val dao = mockk<PasskeyCredentialDao>()
        every { dao.getAllCredentials() } returns flowOf(listOf(row))
        val decoder = mockk<PublicKeyDecoder>()
        every { decoder.decodePublicKey(any(), any()) } throws android.database.SQLException(marker)
        val reader = DestructiveCredentialBatchReader(
            dao = dao,
            publicKeyDecoder = decoder,
            timeProvider = mockk<TimeProvider>(),
            metadataProtectionService = mockk<CredentialMetadataProtectionService>(relaxed = true),
            onCredentialHydrated = {},
        )
        try {
            val before = readLogcat(instrumentation)
            val result = runBlocking { reader.read() }
            assertTrue(result is Outcome.Error)
            assertTrue(rp.all { it == 0.toByte() })
            assertTrue(user.all { it == 0.toByte() })
            val expected = "CredentialRepository: Failed to hydrate destructive credential batch"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("Android hydration-failure diagnostic must reach process Logcat", lines.any { it.contains(expected) })
            assertFalse("Synthetic SQL/row markers must not reach process Logcat", lines.any { it.contains(marker) || it.contains("synthetic-android-hydration-rp") || it.contains("synthetic-android-hydration-user") })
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