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
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.core.security.api.EncryptedMetadataService
import com.chimali.core.security.api.MetadataLookupTokenService
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.dao.RelyingPartyDao
import com.chimali.fido2.data.dao.UserConsentRecordDao
import com.chimali.fido2.data.database.Fido2Database
import com.chimali.fido2.data.repository.CredentialRepositoryImpl
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import java.io.File
import java.io.RandomAccessFile
import java.lang.reflect.Proxy
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class CredentialRepositoryReadDiagnosticT122ProbeTest {
    @Test
    fun credentialReadSqlFailureUsesFixedConfiguredDiagnostic() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val markerBytes = "SEC065_CREDENTIAL_ID_T122".encodeToByteArray().copyOf(CredentialId.MIN_CREDENTIAL_ID_BYTES)
        val credentialId = CredentialId.fromByteArray(markerBytes)
        val encodedMarker = credentialId.encoded
        markerBytes.fill(0)
        val rpMarker = "SEC065_SYNTHETIC_RP_T122"
        val fixedMessages =
            listOf(
                "CredentialRepository: Failed to get credential by ID",
                "CredentialRepository: Failed to get credentials for RP",
                "CredentialRepository: Failed to read credential signing counter",
            )
        val beforeLogcat = instrumentation.readProcessLogcat()
        val beforeCounts = fixedMessages.map { message -> beforeLogcat.lineSequence().count { it.contains(message) } }
        val driver = AndroidSqliteDriver(Fido2Database.Schema, context, null)
        try {
            val database = Fido2Database(driver)
            driver.execute(null, "DROP TABLE passkey_credential", 0)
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
                    publicKeyDecoder = com.chimali.fido2.data.crypto.PublicKeyDecoder(),
                    timeProvider = timeProvider,
                    aggregateService = unusedProxy(AggregateService::class.java),
                    metadataProtectionService = metadataProtection,
                )

            val result = repository.getCredentialById(credentialId)
            assertNull("SQL failure returns no credential", result)
            val byRp = repository.getCredentialsForRp(RpId(rpMarker))
            assertTrue("SQL failure returns an empty success for the RP read", byRp is Outcome.Success && byRp.data.isEmpty())
            val signCount = repository.getSignCount(credentialId)
            assertTrue(
                "SQL failure returns a database error for sign-count lookup",
                signCount is Outcome.Error && signCount.error is DomainError.DatabaseError,
            )
            var appended = logFile.readFrom(start)
            val deadline = System.currentTimeMillis() + 3_000
            while (fixedMessages.any { !appended.contains(it) } && System.currentTimeMillis() < deadline) {
                Thread.sleep(50)
                appended = logFile.readFrom(start)
            }
            fixedMessages.forEach { message -> assertTrue("Private writer contains $message", appended.contains(message)) }
            assertFalse("Private writer omits credential ID", appended.contains(encodedMarker))
            assertFalse("Private writer omits RP ID", appended.contains(rpMarker))

            val logcat = instrumentation.readProcessLogcat()
            fixedMessages.forEachIndexed { index, message ->
                val afterCount = logcat.lineSequence().count { it.contains(message) }
                assertTrue("Logcat receives the fixed diagnostic: $message", afterCount > beforeCounts[index])
            }
            assertFalse("Logcat omits credential ID", logcat.contains(encodedMarker))
            assertFalse("Logcat omits RP ID", logcat.contains(rpMarker))
            assertTrue("Probe uses the isolated diagnostic app", context.packageName.contains("diagnosticdebug"))
        } finally {
            driver.close()
            markerBytes.fill(0)
        }
    }

    @Suppress("UNCHECKED_CAST")
    private fun <T> unusedProxy(type: Class<*>): T =
        Proxy.newProxyInstance(type.classLoader, arrayOf(type)) { _, method, _ ->
            if (method.name == "generateToken") ByteArray(32) { 1 } else null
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
