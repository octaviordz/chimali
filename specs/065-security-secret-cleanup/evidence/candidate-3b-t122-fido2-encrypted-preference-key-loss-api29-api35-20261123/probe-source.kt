package com.chimali.fido2.data.repository

import androidx.security.crypto.EncryptedSharedPreferences
import androidx.security.crypto.MasterKeys
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.io.IOException
import java.security.KeyStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2SettingsEncryptedPreferencesKeyLossT122DeviceTest {
    @Test fun unreadableLegacyKeysetFallsBackWithFixedDiagnostic() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_KEY_LOSS_DETAIL_20261123"
        val fixed = "Failed to read legacy EncryptedSharedPreferences for FIDO2 settings — treating as missing"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val processId = android.os.Process.myPid().toString()
        val matchingBefore = processLines(readLogcat(instrumentation), processId).count { fixed in it }
        val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        val aliasesBefore = keyStore.aliases().toList().toSet()
        var masterAlias: String? = null
        try {
            masterAlias = MasterKeys.getOrCreate(MasterKeys.AES256_GCM_SPEC)
            assertFalse("isolated test package must not have an earlier master key", masterAlias in aliasesBefore)
            val legacy = EncryptedSharedPreferences.create(
                "fido2_settings", masterAlias, context,
                EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
                EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM,
            )
            assertTrue(legacy.edit().putInt("max_credential_count", 42).putInt(marker, 99).commit())
            keyStore.deleteEntry(masterAlias)
            assertFalse("old synthetic master key must be absent", keyStore.containsAlias(masterAlias))
            val replacementAlias = MasterKeys.getOrCreate(MasterKeys.AES256_GCM_SPEC)
            assertEquals("provider should recreate only the isolated package master key", masterAlias, replacementAlias)
            var providerFailure: IOException? = null
            try {
                EncryptedSharedPreferences.create(
                    "fido2_settings", replacementAlias, context,
                    EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
                    EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM,
                )
            } catch (failure: IOException) {
                providerFailure = failure
            }
            assertTrue("replacement key must surface an unreadable encrypted keyset", providerFailure is IOException)
            assertTrue("provider failure must be Tink InvalidProtocolBufferException", providerFailure?.javaClass?.simpleName == "InvalidProtocolBufferException")
            val storedValue = 37
            val store = object : androidx.datastore.core.DataStore<UserPreferences> {
                override val data: Flow<UserPreferences> = flowOf(UserPreferences(maxCredentialCount = storedValue))
                override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences = transform(UserPreferences(maxCredentialCount = storedValue))
            }
            assertEquals(storedValue, Fido2SettingsRepositoryImpl(context, store).getMaxCredentialCount())
            val privateOutput = logFile.readText().drop(oldLength.toInt())
            assertTrue("fixed provider fallback diagnostic should reach configured private writer", fixed in privateOutput)
            assertFalse("synthetic crypto marker must not reach private writer", marker in privateOutput)
            val processLogcat = processLines(readLogcat(instrumentation), processId)
            assertEquals("one fixed provider fallback diagnostic should reach process Logcat", matchingBefore + 1, processLogcat.count { fixed in it })
            assertFalse("synthetic crypto marker must not reach process Logcat", processLogcat.any { marker in it })
        } finally {
            context.deleteSharedPreferences("fido2_settings")
            if (masterAlias != null && masterAlias !in aliasesBefore && keyStore.containsAlias(masterAlias)) keyStore.deleteEntry(masterAlias)
            assertEquals("test-created key must be removed and prior aliases preserved", aliasesBefore, keyStore.aliases().toList().toSet())
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return android.os.ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
    private fun processLines(output: String, processId: String): List<String> = output.lineSequence().filter { " $processId " in it }.toList()
}