package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import app.cash.sqldelight.driver.android.AndroidSqliteDriver
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.security.api.EncryptedMetadataService
import com.chimali.core.security.api.MetadataLookupTokenService
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.dao.RelyingPartyDao
import com.chimali.fido2.data.dao.UserConsentRecordDao
import com.chimali.fido2.data.database.Fido2Database
import com.chimali.fido2.data.repository.CredentialRepositoryImpl
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import java.io.File
import java.io.RandomAccessFile
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CredentialRepositoryResetDiagnosticDebugT122ProbeTest {
    @Test
    fun resetSqlFailureUsesFixedConfiguredDiagnostics() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_RESET_SQL_MARKER_20261126"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val initialLogLength = if (logFile.exists()) logFile.length() else 0L
        Fido2Initializer.init(context)

        val driver = AndroidSqliteDriver(Fido2Database.Schema, context, null)
        try {
            driver.execute(
                null,
                """INSERT INTO relying_party (id, created_at, last_used_at, updated_at, credential_count, encrypted_metadata, icon_url, is_blocked, name)
                    VALUES (X'01', 1, 1, 1, 0, X'02', NULL, 0, X'03')""".trimIndent(),
                0,
            )
            driver.execute(
                null,
                "CREATE TRIGGER fail_t122_reset BEFORE DELETE ON relying_party BEGIN SELECT RAISE(ABORT, '$marker'); END",
                0,
            )

            val database = Fido2Database(driver)
            val timeProvider = TimeProvider()
            val metadataProtection =
                CredentialMetadataProtectionService(
                    object : MetadataLookupTokenService {
                        override fun generateToken(domain: String, value: CharSequence): ByteArray = byteArrayOf(1, 2, 3)
                    },
                    object : EncryptedMetadataService {
                        override fun encrypt(plaintext: ByteArray, associatedData: ByteArray?): ByteArray =
                            error("Unused by empty reset fixture")

                        override fun decrypt(ciphertext: ByteArray, associatedData: ByteArray?): ByteArray =
                            error("Unused by empty reset fixture")
                    },
                )
            val repository =
                CredentialRepositoryImpl(
                    passkeyCredentialDao = PasskeyCredentialDao(database, timeProvider, metadataProtection),
                    relyingPartyDao = RelyingPartyDao(database, timeProvider, metadataProtection),
                    userConsentRecordDao = UserConsentRecordDao(database, metadataProtection),
                    publicKeyDecoder = PublicKeyDecoder(),
                    timeProvider = timeProvider,
                    aggregateService =
                        object : AggregateService<PasskeyCommand, PasskeyState> {
                            override suspend fun getState(
                                aggregateId: String,
                                asOf: kotlinx.datetime.Instant?,
                            ): Result<PasskeyState> = Result.failure(UnsupportedOperationException("Unused by empty reset fixture"))

                            override suspend fun execute(
                                aggregateId: String,
                                command: PasskeyCommand,
                            ): Result<PasskeyState> = Result.failure(UnsupportedOperationException("Unused by empty reset fixture"))
                        },
                    metadataProtectionService = metadataProtection,
                )

            val result = repository.resetAuthenticator()
            assertTrue("SQLite trigger failure returns an error", result is Outcome.Error<*>)
            val error = (result as Outcome.Error<*>).error as DomainError.DatabaseError
            assertEquals("Credential storage operation failed", error.message)
            assertEquals(null, error.cause)

            val appendedPrivateOutput = readAppendedText(logFile, initialLogLength)
            assertTrue(
                "Configured private writer emits the fixed reset diagnostic",
                appendedPrivateOutput.contains("CredentialRepository: Failed to reset authenticator"),
            )
            assertFalse("Private output omits the synthetic trigger marker", appendedPrivateOutput.contains(marker))

            val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
            val processLogcat =
                ParcelFileDescriptor.AutoCloseInputStream(descriptor)
                    .bufferedReader()
                    .use { it.readText() }
            assertFalse("Configured process Logcat omits the synthetic trigger marker", processLogcat.contains(marker))
        } finally {
            driver.close()
        }
    }

    private fun readAppendedText(file: File, offset: Long): String =
        RandomAccessFile(file, "r").use { input ->
            input.seek(offset)
            val byteCount = (input.length() - offset).toInt()
            val bytes = ByteArray(byteCount)
            input.readFully(bytes)
            bytes.toString(Charsets.UTF_8)
        }
}
