package com.chimali.security

import android.content.ContentProvider
import android.content.ContentValues
import android.database.Cursor
import android.net.Uri
import android.os.Binder
import android.os.Bundle
import android.os.Process
import android.content.pm.ApplicationInfo
import app.cash.sqldelight.driver.android.AndroidSqliteDriver
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.model.RelyingParty
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.model.ConsentOperationType
import com.chimali.core.domain.model.SensitiveText
import com.chimali.core.domain.model.UserConsentRecord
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
import com.chimali.fido2.domain.model.PasskeyCredential
import java.io.File
import java.io.IOException
import java.io.RandomAccessFile
import java.security.KeyPairGenerator
import kotlinx.coroutines.runBlocking
import kotlinx.datetime.Instant

/** Temporary, variant-only same-DEX T122 probe endpoint. Never added to the product manifest. */
class T122DiagnosticProbeProvider : ContentProvider() {
    override fun onCreate(): Boolean = true

    override fun query(uri: Uri, projection: Array<out String>?, selection: String?, selectionArgs: Array<out String>?, sortOrder: String?): Cursor? = null
    override fun getType(uri: Uri): String? = null
    override fun insert(uri: Uri, values: ContentValues?): Uri? = null
    override fun delete(uri: Uri, selection: String?, selectionArgs: Array<out String>?): Int = 0
    override fun update(uri: Uri, values: ContentValues?, selection: String?, selectionArgs: Array<out String>?): Int = 0

    override fun call(method: String, arg: String?, extras: Bundle?): Bundle {
        check(method == CALL_METHOD) { "Unsupported T122 probe method" }
        check(Binder.getCallingUid() == Process.myUid()) { "Probe provider requires same-UID instrumentation" }
        val marker = requireNotNull(extras?.getString(MARKER_KEY))
        require(marker.matches(Regex("SEC065_[A-Z0-9_]{12,64}")))
        val appContext = requireNotNull(context)
        val rpPattern = "^https?://[a-zA-Z0-9.-]+(:[0-9]+)?(/[a-zA-Z0-9./_-]*)?$"
        val plainRpPatternMatches = Regex(rpPattern).matches("https://example.com")
        val sensitiveRpOwner = SensitiveText.copyOf("https://example.com")
        val sensitiveRpPatternMatches = try {
            Regex(rpPattern).matches(sensitiveRpOwner)
        } finally {
            sensitiveRpOwner.erase()
        }
        val logFile = appContext.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val driver = AndroidSqliteDriver(Fido2Database.Schema, appContext, null)
        try {
            val (consentFixtureConstructed, consentFixtureFailureKind) = runBlocking { exerciseRepository(driver, marker) }
            val fixedMessages = fixedMessages(consentFixtureConstructed)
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
            check(appended.contains(fixedMessages[0])) { "Private writer missed fixed deletion-event diagnostic" }
            check(appended.lineSequence().count { it.contains(fixedMessages[1]) } >= 2) { "Private writer missed authentication diagnostics" }
            fixedMessages.drop(2).forEach { message -> check(appended.contains(message)) { "Private writer missed fixed repository diagnostic: $message" } }
            check(!appended.contains(marker)) { "Private writer exposed synthetic marker" }
            return Bundle().apply {
                putBoolean("passed", true)
                putString("private_output", appended)
                putString("marker", marker)
                putStringArrayList("fixed_messages", ArrayList(fixedMessages))
                putBoolean("consent_fixture_constructed", consentFixtureConstructed)
                putString("consent_fixture_failure_kind", consentFixtureFailureKind)
                putBoolean("plain_rp_pattern_matches", plainRpPatternMatches)
                putBoolean("sensitive_rp_pattern_matches", sensitiveRpPatternMatches)
                putInt("target_pid", Process.myPid())
                putBoolean("target_debuggable", appContext.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0)
            }
        } finally {
            driver.close()
        }
    }

    private suspend fun exerciseRepository(driver: AndroidSqliteDriver, marker: String): Pair<Boolean, String?> {
        val database = Fido2Database(driver)
        val timeProvider = TimeProvider()
        val metadataProtection = CredentialMetadataProtectionService(
            ProbeMetadataLookupTokenService(),
            ProbeEncryptedMetadataService(),
        )
        val repository = CredentialRepositoryImpl(
            passkeyCredentialDao = PasskeyCredentialDao(database, timeProvider, metadataProtection),
            relyingPartyDao = RelyingPartyDao(database, timeProvider, metadataProtection),
            userConsentRecordDao = UserConsentRecordDao(database, metadataProtection),
            publicKeyDecoder = PublicKeyDecoder(),
            timeProvider = timeProvider,
            aggregateService = FailingAggregateService(marker),
            metadataProtectionService = metadataProtection,
        )
        val credentialId = CredentialId.fromEncoded("QUJDREVGR0hJSktMTU5PUFFSU1RVVldY")
        val publicKey = KeyPairGenerator.getInstance("EC").apply { initialize(256) }.generateKeyPair().public
        val syntheticCredential = PasskeyCredential.create(
            id = credentialId,
            rpId = RpId("https://example.com"),
            userId = UserId("${marker}_SAVE_USER"),
            userName = "${marker}_SAVE_NAME",
            userDisplayName = "Synthetic Display",
            publicKey = publicKey,
            aaguid = ByteArray(16),
            credentialId = credentialId.toByteArray(),
            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
        )
        driver.execute(null, "CREATE TRIGGER fail_passkey_insert BEFORE INSERT ON passkey_credential BEGIN SELECT RAISE(ABORT, 'synthetic'); END", 0)
        val saveFailureRepository = CredentialRepositoryImpl(
            PasskeyCredentialDao(database, timeProvider, metadataProtection),
            RelyingPartyDao(database, timeProvider, metadataProtection),
            UserConsentRecordDao(database, metadataProtection),
            PublicKeyDecoder(), timeProvider, SuccessfulAggregateService(), metadataProtection,
        )
        checkFailure(saveFailureRepository.saveCredential(syntheticCredential), marker, "Credential storage operation failed")
        driver.execute(null, "DROP TRIGGER fail_passkey_insert", 0)
        val failingProjectionProtection = CredentialMetadataProtectionService(
            ProbeMetadataLookupTokenService(), ProbeFailingEncryptedMetadataService(marker),
        )
        val projectionFailureRepository = CredentialRepositoryImpl(
            PasskeyCredentialDao(database, timeProvider, failingProjectionProtection),
            RelyingPartyDao(database, timeProvider, failingProjectionProtection),
            UserConsentRecordDao(database, failingProjectionProtection),
            PublicKeyDecoder(), timeProvider, SuccessfulAggregateService(), failingProjectionProtection,
        )
        checkFailure(projectionFailureRepository.saveCredential(syntheticCredential), marker, "Failed to project credential")
        syntheticCredential.eraseSensitiveText()
        checkFailure(repository.deleteCredential(credentialId), marker, "Failed to persist credential deletion event")
        checkFailure(repository.updateSignCount(credentialId, 9L), marker, "Failed to persist credential authentication event")
        checkFailure(repository.updateLastUsedAt(credentialId), marker, "Failed to persist credential last-used event")

        var consentFixtureFailureKind: String? = null
        val consent = try {
            UserConsentRecord.fromText(
                id = "${marker}_CONSENT",
                operationType = ConsentOperationType.REGISTRATION,
                rpId = "https://example.com",
            )
        } catch (failure: IllegalArgumentException) {
            consentFixtureFailureKind = when (failure.message) {
                "Consent timestamp cannot be in the future" -> "future_timestamp"
                "RP ID must be a valid domain or HTTPS origin" -> "rp_id_validation"
                "Consent record ID cannot be blank" -> "blank_id"
                else -> "other_validation"
            }
            null
        }
        if (consent != null) {
            driver.execute(null, "DROP TABLE user_consent_record", 0)
            try {
                checkFailure(repository.saveUserConsent(consent), marker, "Credential storage operation failed")
            } finally {
                consent.eraseSensitiveText()
            }
        }
        driver.execute(null, "DROP TABLE passkey_credential", 0)
        val statistics = repository.getCredentialStatistics()
        check(statistics.totalCredentials == 0 && statistics.expiredCredentials == 0)
        check(!repository.credentialExists(RpId("https://example.com"), UserId("${marker}_USER")))
        checkFailure(repository.updateLastUsedAt(credentialId), marker, "Credential storage operation failed")
        val sqlFailureRepository = CredentialRepositoryImpl(
            passkeyCredentialDao = PasskeyCredentialDao(database, timeProvider, metadataProtection),
            relyingPartyDao = RelyingPartyDao(database, timeProvider, metadataProtection),
            userConsentRecordDao = UserConsentRecordDao(database, metadataProtection),
            publicKeyDecoder = PublicKeyDecoder(),
            timeProvider = timeProvider,
            aggregateService = SuccessfulAggregateService(),
            metadataProtectionService = metadataProtection,
        )
        checkFailure(sqlFailureRepository.deleteCredential(credentialId), marker, "Credential storage operation failed")
        checkFailure(sqlFailureRepository.updateSignCount(credentialId, 10L), marker, "Failed to update credential signing counter")
        val signCountFailure = repository.getSignCount(credentialId)
        check(signCountFailure is Outcome.Error)
        check((signCountFailure as Outcome.Error).error.message == "Failed to read credential signing counter")
        checkFailure(repository.validateCredentialCreationForText("https://example.com", "${marker}_USER"), marker, "Credential storage operation failed")

        val relyingParty = RelyingParty.create(RpId("https://example.com"), "${marker}_RP_NAME")
        try {
            driver.execute(null, "CREATE TRIGGER fail_rp_insert BEFORE INSERT ON relying_party BEGIN SELECT RAISE(ABORT, 'synthetic'); END", 0)
            checkFailure(repository.saveRelyingParty(relyingParty), marker, "Credential storage operation failed")
            driver.execute(null, "DROP TRIGGER fail_rp_insert", 0)
            val rpIdText = "https://example.com"
            val rpIdHex = rpIdText.encodeToByteArray().joinToString("") { byte -> "%02X".format(byte) }
            val nameHex = "${marker}_RP_NAME".encodeToByteArray().joinToString("") { byte -> "%02X".format(byte) }
            driver.execute(
                null,
                "INSERT INTO relying_party (id, created_at, updated_at, credential_count, name, encrypted_metadata) " +
                    "VALUES (X'$rpIdHex', 1700000000000, 1700000000000, 0, X'$nameHex', X'010203')",
                0,
            )
            val updateFailure = repository.updateRelyingParty(RpId(rpIdText)) { current ->
                driver.execute(null, "DROP TABLE relying_party", 0)
                current
            }
            checkFailure(updateFailure, marker, "Credential storage operation failed")
            check(repository.getRelyingParty(RpId(rpIdText)) == null)
        } finally {
            relyingParty.eraseSensitiveText()
        }
        return (consent != null) to consentFixtureFailureKind
    }

    private fun checkFailure(outcome: Outcome<Unit, *>, marker: String, fixedMessage: String) {
        check(outcome is Outcome.Error) { "Repository did not return Outcome.Error" }
        val message = (outcome as Outcome.Error).error.message
        check(message == fixedMessage) { "Repository error wording was not fixed" }
        check(!message.contains(marker)) { "Returned error exposed synthetic marker" }
    }

    private class ProbeMetadataLookupTokenService : MetadataLookupTokenService {
        override fun generateToken(domain: String, value: CharSequence): ByteArray = ByteArray(32) { 1 }
    }

    private class ProbeEncryptedMetadataService : EncryptedMetadataService {
        override fun encrypt(plaintext: ByteArray, associatedData: ByteArray?): ByteArray = byteArrayOf(1, 2, 3)
        override fun decrypt(ciphertext: ByteArray, associatedData: ByteArray?): ByteArray = error("Unused by this probe")
    }
    private class ProbeFailingEncryptedMetadataService(private val marker: String) : EncryptedMetadataService {
        override fun encrypt(plaintext: ByteArray, associatedData: ByteArray?): ByteArray = throw IllegalArgumentException(marker)
        override fun decrypt(ciphertext: ByteArray, associatedData: ByteArray?): ByteArray = error("Unused by this probe")
    }
    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { file ->
            file.seek(offset)
            ByteArray((file.length() - offset).toInt()).also(file::readFully).decodeToString()
        }
    }

    private class FailingAggregateService(private val marker: String) : AggregateService<PasskeyCommand, PasskeyState> {
        override suspend fun getState(aggregateId: String, asOf: Instant?): Result<PasskeyState> = Result.failure(IOException(marker))
        override suspend fun execute(aggregateId: String, command: PasskeyCommand): Result<PasskeyState> = Result.failure(IOException(marker))
    }

    private class SuccessfulAggregateService : AggregateService<PasskeyCommand, PasskeyState> {
        override suspend fun getState(aggregateId: String, asOf: Instant?): Result<PasskeyState> = Result.success(PasskeyState())
        override suspend fun execute(aggregateId: String, command: PasskeyCommand): Result<PasskeyState> = Result.success(PasskeyState())
    }

    private fun fixedMessages(consentFixtureConstructed: Boolean) = listOf(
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
        "CredentialRepository: Failed to save credential",
        "CredentialRepository: Failed to project credential",
        "CredentialRepository: Failed to get all credentials",
    ) + if (consentFixtureConstructed) listOf("CredentialRepository: Failed to save user consent") else emptyList()

    companion object {
        const val CALL_METHOD = "run-credential-repository-aggregate-failures"
        const val MARKER_KEY = "syntheticMarker"
    }
}
