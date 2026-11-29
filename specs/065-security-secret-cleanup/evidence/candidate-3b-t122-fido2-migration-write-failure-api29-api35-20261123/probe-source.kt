package com.chimali.fido2.data.repository

import android.content.Context
import android.content.SharedPreferences
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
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
class Fido2SettingsMigrationWriteFailureT122DeviceTest {
    @Test fun migrationWriteFailureLogsFixedFallbackAndPreservesLegacyValue() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val appContext = instrumentation.targetContext
        val isolatedContext = instrumentation.context
        Fido2Initializer.init(appContext)
        val marker = "SEC065_T122_MIGRATION_WRITE_DETAIL_20261123"
        val fixed = "Failed to read legacy EncryptedSharedPreferences for FIDO2 settings — treating as missing"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val processId = android.os.Process.myPid().toString()
        val matchingBefore = processLines(readLogcat(instrumentation), processId).count { fixed in it }
        val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        val aliasesBefore = keyStore.aliases().toList()
        val masterAlias = MasterKeys.getOrCreate(MasterKeys.AES256_GCM_SPEC)
        val legacyPrefs = EncryptedSharedPreferences.create(
            "fido2_settings", masterAlias, isolatedContext,
            EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
            EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM,
        )
        val legacyValue = 42
        assertTrue(legacyPrefs.edit().putInt("max_credential_count", legacyValue).commit())
        val storedValue = 37
        val baseStore = object : androidx.datastore.core.DataStore<UserPreferences> {
            override val data: Flow<UserPreferences> = flowOf(UserPreferences(maxCredentialCount = storedValue))
            override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences = throw IOException(marker)
        }
        try {
            val repository = Fido2SettingsRepositoryImpl(isolatedContext, baseStore)
            assertEquals(storedValue, repository.getMaxCredentialCount())
            assertTrue("failed migration must retain the legacy value for retry", legacyPrefs.contains("max_credential_count"))
            val privateOutput = logFile.readText().drop(oldLength.toInt())
            assertTrue("fixed fallback diagnostic should reach configured private writer", fixed in privateOutput)
            assertFalse("write failure detail must not reach the private writer", marker in privateOutput)
            val processLogcat = processLines(readLogcat(instrumentation), processId)
            assertEquals("one new fixed fallback warning should reach process Logcat", matchingBefore + 1, processLogcat.count { fixed in it })
            assertFalse("write failure detail must not reach process Logcat", processLogcat.any { marker in it })
        } finally {
            isolatedContext.deleteSharedPreferences("fido2_settings")
            if (masterAlias !in aliasesBefore && keyStore.containsAlias(masterAlias)) keyStore.deleteEntry(masterAlias)
            assertEquals("only the test-created master key is removed", aliasesBefore.toSet(), keyStore.aliases().toList().toSet())
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return android.os.ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
    private fun processLines(output: String, processId: String): List<String> = output.lineSequence().filter { " $processId " in it }.toList()
}