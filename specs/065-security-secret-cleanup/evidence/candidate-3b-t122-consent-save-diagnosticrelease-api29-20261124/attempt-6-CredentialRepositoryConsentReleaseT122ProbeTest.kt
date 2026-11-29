package com.chimali.security

import android.content.pm.ApplicationInfo
import android.database.SQLException
import app.cash.sqldelight.db.SqlDriver
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.passkey.PasskeyCommand
import com.chimali.core.domain.eventsourcing.passkey.PasskeyState
import com.chimali.core.domain.model.ConsentOperationType
import com.chimali.core.domain.model.UserConsentRecord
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
import java.lang.reflect.Proxy
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CredentialRepositoryConsentReleaseT122ProbeTest {
    @Test
    fun sqlDriverFailureUsesFixedConfiguredReleaseDiagnostic() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        assertEquals("Release-derived target is not debuggable", 0, context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE)
        File(context.filesDir, "logs").deleteRecursively()
        Fido2Initializer.init(context)

        val marker = "SEC065_T122_CONSENT_SQL_RELEASE_20261124"
        var consentInsertCalls = 0
        val driver =
            Proxy.newProxyInstance(
                SqlDriver::class.java.classLoader,
                arrayOf(SqlDriver::class.java),
            ) { _, method, arguments ->
                if (method.name == "execute") {
                    val sql = arguments?.getOrNull(1) as? String
                    assertTrue("Consent insert reached SQLDelight driver", sql?.trimStart()?.startsWith("INSERT INTO user_consent_record") == true)
                    assertFalse("SQL statement contains no synthetic marker", sql.orEmpty().contains(marker))
                    consentInsertCalls++
                    throw SQLException("private=$marker")
                }
                when (method.name) {
                    "close", "addListener", "removeListener", "notifyListeners" -> null
                    "currentTransaction" -> null
                    "toString" -> "T122 synthetic failure driver"
                    else -> throw UnsupportedOperationException("Unexpected SQL driver operation: ${method.name}")
                }
            } as SqlDriver
        val database = Fido2Database(driver)
        val lookupService =
            object : MetadataLookupTokenService {
                override fun generateToken(domain: String, value: CharSequence): ByteArray = byteArrayOf(0x31, 0x32, 0x33)
            }
        val unusedEncryptionService =
            object : EncryptedMetadataService {
                override fun encrypt(plaintext: ByteArray, associatedData: ByteArray?): ByteArray = error("Not used by consent insert")

                override fun decrypt(ciphertext: ByteArray, associatedData: ByteArray?): ByteArray = error("Not used by consent insert")
            }
        val metadataProtection = CredentialMetadataProtectionService(lookupService, unusedEncryptionService)
        val timeProvider = TimeProvider()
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
                        ): Result<PasskeyState> = Result.failure(UnsupportedOperationException("Unused by consent save"))

                        override suspend fun execute(
                            aggregateId: String,
                            command: PasskeyCommand,
                        ): Result<PasskeyState> = Result.failure(UnsupportedOperationException("Unused by consent save"))
                    },
                metadataProtectionService = metadataProtection,
            )
        val consent = newSyntheticConsent(marker, "https://example.com/${marker}_RP")

        try {
            val result = repository.saveUserConsent(consent)
            assertTrue("SQL driver SQLException returns an error", result is Outcome.Error<*>)
            val error = (result as Outcome.Error<*>).error as DomainError.DatabaseError
            assertEquals("Credential storage operation failed", error.message)
            assertEquals(null, error.cause)
            assertEquals("One SQLDelight insert was attempted", 1, consentInsertCalls)

            val output = File(context.filesDir, "logs/fido2_crash_log.txt").readText()
            assertTrue("Configured release writer emits fixed consent diagnostic", output.contains("CredentialRepository: Failed to save user consent"))
            assertFalse("Configured release writer omits synthetic exception marker", output.contains(marker))
            assertFalse("Configured release writer omits SQL exception detail", output.contains("private="))
        } finally {
            consent.eraseSensitiveText()
        }
    }

    private fun newSyntheticConsent(id: String, rp: String): UserConsentRecord {
        val unsafeClass = Class.forName("sun.misc.Unsafe")
        val unsafeField = unsafeClass.getDeclaredField("theUnsafe").apply { isAccessible = true }
        val unsafe = unsafeField.get(null)
        val consent = unsafeClass.getMethod("allocateInstance", Class::class.java).invoke(unsafe, UserConsentRecord::class.java) as UserConsentRecord
        fun set(name: String, value: Any?) {
            UserConsentRecord::class.java.getDeclaredField(name).apply { isAccessible = true }.set(consent, value)
        }
        set("id", id)
        set("operationType", ConsentOperationType.REGISTRATION)
        val sensitiveTextClass = Class.forName("com.chimali.core.domain.model.SensitiveText")
        val companion = sensitiveTextClass.getDeclaredField("Companion").apply { isAccessible = true }.get(null)
        val copyFactory =
            companion.javaClass.declaredMethods.single { method ->
                method.parameterTypes.contentEquals(arrayOf(CharSequence::class.java)) && method.returnType == sensitiveTextClass
            }.apply { isAccessible = true }
        val rpOwner = copyFactory.invoke(if (java.lang.reflect.Modifier.isStatic(copyFactory.modifiers)) null else companion, rp)
        set("rpIdOwner", rpOwner)
        set("credentialId", null)
        val instantClass = Class.forName("kotlinx.datetime.Instant")
        val instant = instantClass.getDeclaredConstructor(java.time.Instant::class.java).apply { isAccessible = true }.newInstance(java.time.Instant.now())
        set("timestamp", instant)
        set("isBiometricUsed", false)
        set("isPinUsed", false)
        set("ipAddress", null)
        set("userAgent", null)
        set("deviceId", null)
        return consent
    }
}
