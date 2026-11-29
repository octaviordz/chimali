package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import app.cash.sqldelight.driver.android.AndroidSqliteDriver
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.model.RelyingParty
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.domain.valueobject.UserId
import com.chimali.core.security.api.EncryptedMetadataService
import com.chimali.core.security.api.MetadataLookupTokenService
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.dao.RelyingPartyDao
import com.chimali.fido2.data.dao.UserConsentRecordDao
import com.chimali.fido2.data.database.Fido2Database
import com.chimali.fido2.data.repository.CredentialRepositoryImpl
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import com.chimali.fido2.domain.model.SensitiveCredentialText
import java.io.File
import java.io.IOException
import java.io.RandomAccessFile
import java.lang.reflect.Proxy
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.flow.toList
import kotlinx.datetime.Instant
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Exercises real repository event-failure branches with an isolated in-memory database. */
@RunWith(AndroidJUnit4::class)
class CredentialRepositoryAggregateFailureConfiguredT122ProbeTest {
    @Test
    fun aggregateFailuresEmitOnlyFixedConfiguredDiagnostics() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = requireNotNull(InstrumentationRegistry.getArguments().getString("syntheticMarker"))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val fixedMessages =
            listOf(
                "Failed to persist credential deletion event",
                "Failed to persist authentication event",
                "CredentialRepository: Failed to check credential existence",
                "CredentialRepository: Failed to update last used timestamp",
                "CredentialRepository: Failed to save relying party",
                "CredentialRepository: Failed to get RP",
                "CredentialRepository: Failed to update relying party",
                "CredentialRepository: Failed to read credential signing counter",
                "CredentialRepository: Credential creation validation failed",
                "CredentialRepository: Failed to delete credential",
                "CredentialRepository: Failed to update credential signing counter",
                "CredentialRepository: Failed to get paged credentials",
                "CredentialRepository: Failed to get paged credentials for RP",
                "CredentialRepository: Failed to get credentials for RP",
                "CredentialRepository: Failed to get credential summaries for RP",
                "CredentialRepository: Failed to get credential count for RP",
                "CredentialRepository: Failed to get credentials by RP ID",
                "CredentialRepository: Failed to get credentials by user ID",
                "CredentialRepository: Failed to get all credentials",
                "Credential search failed",
                "CredentialRepository: Failed to get recently unused credentials",
                "CredentialRepository: Failed to get credentials requiring UV",
                "CredentialRepository: Failed to get expired credentials",
                "Skipping malformed credential metadata",
                "CredentialRepository: Rejected malformed credential summary query",
                "CredentialRepository: Rejected malformed credential summary",
            )
        val beforeLogcat = instrumentation.readProcessLogcat()
        val beforeCounts = fixedMessages.map { message -> beforeLogcat.lineSequence().count { it.contains(message) } }
        val driver = AndroidSqliteDriver(Fido2Database.Schema, context, null)
        try {
            val database = Fido2Database(driver)
            val timeProvider = TimeProvider()
            val metadataProtection =
                CredentialMetadataProtectionService(
                    unusedProxy(MetadataLookupTokenService::class.java),
                    unusedProxy(EncryptedMetadataService::class.java),
                )
            val repository =
                CredentialRepositoryImpl(
                    passkeyCredentialDao = PasskeyCredentialDao(database, timeProvider, metadataProtection),
                    relyingPartyDao = RelyingPartyDao(database, timeProvider, metadataProtection),
                    userConsentRecordDao = UserConsentRecordDao(database, metadataProtection),
                    publicKeyDecoder = PublicKeyDecoder(),
                    timeProvider = timeProvider,
                    aggregateService = FailingAggregateService(marker),
                    metadataProtectionService = metadataProtection,
                )
            val credentialId = CredentialId.fromEncoded("QUJDREVGR0hJSktMTU5PUFFSU1RVVldY")

            val delete = repository.deleteCredential(credentialId)
            assertFailureDoesNotExposeMarker(delete, marker, "Failed to persist credential deletion event")
            val signCount = repository.updateSignCount(credentialId, 9L)
            assertFailureDoesNotExposeMarker(signCount, marker, "Failed to persist credential authentication event")
            val lastUsed = repository.updateLastUsedAt(credentialId)
            assertFailureDoesNotExposeMarker(lastUsed, marker, "Failed to persist credential last-used event")

            val encodedCredentialId = "QUJDREVGR0hJSktMTU5PUA=="
            val rpIdHex = "https://private.example".encodeToByteArray().joinToString("") { byte -> "%02X".format(byte) }
            val indexHex = "01".repeat(32)
            driver.execute(
                null,
                "INSERT INTO passkey_credential " +
                    "(id, created_at, updated_at, aaguid, cose_algorithm, credential_id, cred_protect_policy, " +
                    "derivation_profile, encrypted_metadata, label, public_key, rp_id, rp_id_index, rp_name, " +
                    "sign_count, user_display_name, user_id, user_id_index, user_name) VALUES " +
                    "('$encodedCredentialId', 1700000000000, 1700000000000, 'AAAAAAAAAAAAAAAAAAAAAA==', -7, " +
                    "'$encodedCredentialId', 1, 'chimali-local-hdk-p256-v1', NULL, NULL, '!', " +
                    "X'$rpIdHex', X'$indexHex', X'73796E7468657469632D7270', 0, " +
                    "X'73796E7468657469632D646973706C6179', X'73796E7468657469632D75736572', " +
                    "X'$indexHex', X'73796E7468657469632D6E616D65')",
                0,
            )
            assertTrue("Malformed page row is skipped", (repository.getPagedCredentials(10L, 0L) as Outcome.Success).data.isEmpty())
            assertTrue(
                "Malformed RP page row is skipped",
                (repository.getPagedCredentialsByRpId(RpId("https://private.example"), 10L, 0L) as Outcome.Success).data.isEmpty(),
            )
            val malformedSummary = repository.getCredentialSummariesForRp(RpId("https://private.example"))
            assertTrue("Malformed summary row returns a validation error", malformedSummary is Outcome.Error)
            val rejectingMetadataProtection =
                CredentialMetadataProtectionService(
                    rejectingLookupTokenService(),
                    unusedProxy(EncryptedMetadataService::class.java),
                )
            val rejectedQueryRepository =
                CredentialRepositoryImpl(
                    passkeyCredentialDao = PasskeyCredentialDao(database, timeProvider, rejectingMetadataProtection),
                    relyingPartyDao = RelyingPartyDao(database, timeProvider, rejectingMetadataProtection),
                    userConsentRecordDao = UserConsentRecordDao(database, rejectingMetadataProtection),
                    publicKeyDecoder = PublicKeyDecoder(),
                    timeProvider = timeProvider,
                    aggregateService = FailingAggregateService(marker),
                    metadataProtectionService = rejectingMetadataProtection,
                )
            val malformedQuery = rejectedQueryRepository.getCredentialSummariesForRpText("https://private.example")
            assertTrue("Rejected summary query returns a validation error", malformedQuery is Outcome.Error)

            driver.execute(null, "DROP TABLE passkey_credential", 0)
            assertTrue("Paged read maps SQL failure to an error", repository.getPagedCredentials(10L, 0L) is Outcome.Error)
            assertTrue(
                "RP-paged read maps SQL failure to an error",
                repository.getPagedCredentialsByRpId(RpId("https://private.example"), 10L, 0L) is Outcome.Error,
            )
            assertTrue(
                "RP summary read retains the empty fallback",
                (repository.getCredentialSummariesForRp(RpId("https://private.example")) as Outcome.Success).data.isEmpty(),
            )
            assertEquals("RP credential count retains the zero fallback", 0, repository.getCredentialCountByRpId(RpId("https://private.example")))
            assertTrue(
                "Full RP read retains the empty fallback",
                (repository.getCredentialsForRp(RpId("https://private.example")) as Outcome.Success).data.isEmpty(),
            )
            assertTrue(repository.getCredentialsByRpId(RpId("https://private.example")).toList().isEmpty())
            assertTrue(repository.getCredentialsByUserId(UserId("${marker}_USER")).toList().isEmpty())
            assertTrue(repository.getAllCredentials().toList().isEmpty())
            val searchQuery = SensitiveCredentialText.copyOf(marker)
            try {
                assertTrue(repository.searchCredentials(searchQuery).toList().isEmpty())
            } finally {
                searchQuery.erase()
            }
            assertTrue(repository.getRecentlyUnusedCredentials(30L).toList().isEmpty())
            assertTrue(repository.getCredentialsRequiringUserVerification().toList().isEmpty())
            assertTrue(repository.getExpiredCredentials(30L).toList().isEmpty())
            assertFalse(
                "SQL failure returns false from credential existence check",
                repository.credentialExists(RpId(marker), UserId("${marker}_USER")),
            )
            val lastUsedSqlFailure = repository.updateLastUsedAt(credentialId)
            assertFailureDoesNotExposeMarker(lastUsedSqlFailure, marker, "Credential storage operation failed")
            val sqlFailureRepository =
                CredentialRepositoryImpl(
                    passkeyCredentialDao = PasskeyCredentialDao(database, timeProvider, metadataProtection),
                    relyingPartyDao = RelyingPartyDao(database, timeProvider, metadataProtection),
                    userConsentRecordDao = UserConsentRecordDao(database, metadataProtection),
                    publicKeyDecoder = PublicKeyDecoder(),
                    timeProvider = timeProvider,
                    aggregateService = SuccessfulAggregateService(),
                    metadataProtectionService = metadataProtection,
                )
            val deleteSqlFailure = sqlFailureRepository.deleteCredential(credentialId)
            assertFailureDoesNotExposeMarker(deleteSqlFailure, marker, "Credential storage operation failed")
            val updateSignCountSqlFailure = sqlFailureRepository.updateSignCount(credentialId, 10L)
            assertFailureDoesNotExposeMarker(updateSignCountSqlFailure, marker, "Failed to update credential signing counter")
            val signCountSqlFailure = repository.getSignCount(credentialId)
            assertTrue("Sign-count SQL failure returns an error", signCountSqlFailure is Outcome.Error)
            assertEquals(
                "Sign-count error uses fixed wording",
                "Failed to read credential signing counter",
                (signCountSqlFailure as Outcome.Error).error.message,
            )
            val validationSqlFailure = repository.validateCredentialCreationForText("https://private.example", "${marker}_USER")
            assertFailureDoesNotExposeMarker(validationSqlFailure, marker, "Credential storage operation failed")

            val relyingParty = RelyingParty.create(RpId("https://private.example"), "${marker}_RP_NAME")
            try {
                driver.execute(
                    null,
                    "CREATE TRIGGER fail_rp_insert BEFORE INSERT ON relying_party BEGIN SELECT RAISE(ABORT, 'synthetic'); END",
                    0,
                )
                val relyingPartySaveFailure = repository.saveRelyingParty(relyingParty)
                assertFailureDoesNotExposeMarker(relyingPartySaveFailure, marker, "Credential storage operation failed")
                driver.execute(null, "DROP TRIGGER fail_rp_insert", 0)
                val rpIdText = "https://private.example"
                val rpIdHex = rpIdText.encodeToByteArray().joinToString("") { byte -> "%02X".format(byte) }
                val nameHex = "${marker}_RP_NAME".encodeToByteArray().joinToString("") { byte -> "%02X".format(byte) }
                driver.execute(
                    null,
                    "INSERT INTO relying_party (id, created_at, updated_at, credential_count, name, encrypted_metadata) " +
                        "VALUES (X'$rpIdHex', 1700000000000, 1700000000000, 0, X'$nameHex', X'010203')",
                    0,
                )
                val relyingPartyUpdateFailure = repository.updateRelyingParty(RpId(rpIdText)) { current ->
                    driver.execute(null, "DROP TABLE relying_party", 0)
                    current
                }
                assertFailureDoesNotExposeMarker(relyingPartyUpdateFailure, marker, "Credential storage operation failed")
                assertEquals("RP read failure returns null", null, repository.getRelyingParty(RpId(rpIdText)))
            } finally {
                relyingParty.eraseSensitiveText()
            }

            var appended = logFile.readFrom(start)
            val deadline = System.currentTimeMillis() + 5_000L
            while (
                (fixedMessages.any { message -> appended.lineSequence().none { it.contains(message) } } ||
                    appended.lineSequence().count { it.contains(fixedMessages[1]) } < 2) &&
                System.currentTimeMillis() < deadline
            ) {
                Thread.sleep(50L)
                appended = logFile.readFrom(start)
            }
            assertTrue("Private file contains the fixed deletion-event label", appended.contains(fixedMessages[0]))
            assertTrue("Private file contains both fixed authentication-event labels", appended.lineSequence().count { it.contains(fixedMessages[1]) } >= 2)
            assertTrue(
                "Both paged malformed-row warnings were emitted",
                appended.lineSequence().count { it.contains("Skipping malformed credential metadata") } >= 2,
            )
            fixedMessages.drop(2).forEach { message -> assertTrue("Private file contains $message", appended.contains(message)) }
            assertFalse("Private output omits the aggregate exception marker", appended.contains(marker))

            val logcat = instrumentation.readProcessLogcat()
            fixedMessages.forEachIndexed { index, message ->
                val afterCount = logcat.lineSequence().count { it.contains(message) }
                assertTrue("Configured Logcat records $message", afterCount > beforeCounts[index])
            }
            assertFalse("App-process Logcat omits the aggregate exception marker", logcat.contains(marker))
            assertTrue("Probe uses the isolated diagnostic app", context.packageName.contains("diagnosticdebug"))
        } finally {
            driver.close()
        }
    }

    private fun assertFailureDoesNotExposeMarker(
        outcome: Outcome<Unit, *>,
        marker: String,
        fixedMessage: String,
    ) {
        assertTrue("Repository reports an Outcome.Error", outcome is Outcome.Error)
        val message = (outcome as Outcome.Error).error.message
        assertEquals("Repository error uses fixed wording", fixedMessage, message)
        assertFalse("Returned error omits the aggregate marker", message.contains(marker))
    }

    private class FailingAggregateService(private val marker: String) : AggregateService<PasskeyCommand, PasskeyState> {
        override suspend fun getState(
            aggregateId: String,
            asOf: Instant?,
        ): Result<PasskeyState> = Result.failure(IOException(marker))

        override suspend fun execute(
            aggregateId: String,
            command: PasskeyCommand,
        ): Result<PasskeyState> = Result.failure(IOException(marker))
    }

    private class SuccessfulAggregateService : AggregateService<PasskeyCommand, PasskeyState> {
        override suspend fun getState(
            aggregateId: String,
            asOf: Instant?,
        ): Result<PasskeyState> = Result.success(PasskeyState())

        override suspend fun execute(
            aggregateId: String,
            command: PasskeyCommand,
        ): Result<PasskeyState> = Result.success(PasskeyState())
    }

    private fun rejectingLookupTokenService(): MetadataLookupTokenService =
        Proxy.newProxyInstance(
            MetadataLookupTokenService::class.java.classLoader,
            arrayOf(MetadataLookupTokenService::class.java),
        ) { _, method, _ ->
            if (method.name == "generateToken") throw IllegalArgumentException("synthetic malformed summary query")
            null
        } as MetadataLookupTokenService

    @Suppress("UNCHECKED_CAST")
    private fun <T> unusedProxy(type: Class<*>): T =
        Proxy.newProxyInstance(type.classLoader, arrayOf(type)) { _, method, _ ->
            when (method.name) {
                "generateToken" -> ByteArray(32) { 1 }
                "encrypt" -> byteArrayOf(1, 2, 3)
                else -> null
            }
        } as T

    private fun android.app.Instrumentation.readProcessLogcat(): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { file ->
            file.seek(offset)
            ByteArray((file.length() - offset).toInt()).also(file::readFully).decodeToString()
        }
    }
}
