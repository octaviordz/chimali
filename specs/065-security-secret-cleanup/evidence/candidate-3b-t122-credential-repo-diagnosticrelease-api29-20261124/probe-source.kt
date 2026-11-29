package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import android.content.pm.ApplicationInfo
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
import java.io.File
import java.io.IOException
import java.io.RandomAccessFile
import java.lang.reflect.Proxy
import kotlinx.coroutines.runBlocking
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
        val instrumentationEvidenceDir = instrumentation.context.filesDir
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

            driver.execute(null, "DROP TABLE passkey_credential", 0)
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
            fixedMessages.drop(2).forEach { message -> assertTrue("Private file contains $message", appended.contains(message)) }
            assertFalse("Private output omits the aggregate exception marker", appended.contains(marker))
            Log.i("T122Capture", "PRIVATE_WRITER_BEGIN\n$appended\nPRIVATE_WRITER_END")

            val logcat = instrumentation.readProcessLogcat()
            val targetIsDebuggable = context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0
            val logcatCounts = fixedMessages.map { message -> logcat.lineSequence().count { it.contains(message) } }
            assertFalse("App-process Logcat omits the aggregate exception marker", logcat.contains(marker))
            Log.i("T122Capture", "LOGCAT_ASSERTIONS_BEGIN\n" +
                "pid=${Process.myPid()} target_debuggable=$targetIsDebuggable marker_present=${logcat.contains(marker)}\n" +
                    fixedMessages.mapIndexed { index, message ->
                        "$message count=${logcat.lineSequence().count { it.contains(message) }} before=${beforeCounts[index]}"
                    }.joinToString("\n"),
            )

            val sqliteLines = instrumentation.readPlatformSqliteLogcat().lineSequence()
                .filter { " ${Process.myPid()} " in it && "SQLiteLog" in it }
                .toList()
            val sqliteMarker = "${marker}_RP_NAME"
            val sqliteHex = sqliteMarker.encodeToByteArray().joinToString("") { byte -> "%02X".format(byte) }
            val markerMatches = sqliteLines.count { it.contains(marker) || it.contains(sqliteHex) }
            val sanitizedSqlite = sqliteLines.map { it.replace(marker, "[SYNTHETIC_MARKER]").replace(sqliteHex, "[SYNTHETIC_HEX]") }
            assertTrue("PID-scoped SQLiteLog should show the synthetic missing-table failures", sqliteLines.isNotEmpty())
            assertEquals("PID-scoped SQLiteLog omits synthetic marker variants", 0, markerMatches)
            Log.i("T122Capture", "SQLITE_LOGCAT_BEGIN\n" +
                "pid=${Process.myPid()} lines=${sqliteLines.size} marker_matches=$markerMatches\n" + sanitizedSqlite.joinToString("\n"),
            )
            assertTrue(
                "Probe uses an isolated diagnostic app",
                context.packageName.contains("diagnosticdebug") || context.packageName.contains("diagnosticrelease"),
            )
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

    @Suppress("UNCHECKED_CAST")
    private fun <T> unusedProxy(type: Class<*>): T =
        Proxy.newProxyInstance(type.classLoader, arrayOf(type)) { _, method, _ ->
            when (method.name) {
                "generateToken" -> ByteArray(32) { 1 }
                "encrypt" -> byteArrayOf(1, 2, 3)
                else -> null
            }
        } as T


    private fun android.app.Instrumentation.readPlatformSqliteLogcat(): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -v threadtime --pid=${Process.myPid()} -s SQLiteLog:E")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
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
