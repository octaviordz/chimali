package com.chimali.security

import androidx.security.crypto.EncryptedSharedPreferences
import androidx.security.crypto.MasterKeys
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.fido2.data.repository.Fido2SettingsRepositoryImpl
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
class Fido2SettingsMigrationWriteFailureReleaseT122DeviceTest {
    @Test fun migrationWriteFailureUsesPrivateReleaseWriterOnly() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val appContext = instrumentation.targetContext
        val isolatedContext = appContext
        val marker = "SEC065_T122_RELEASE_MIGRATION_WRITE_DETAIL_20261123"
        val fixed = "Failed to read legacy EncryptedSharedPreferences for FIDO2 settings — treating as missing"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val processId = android.os.Process.myPid().toString()
        val matchingBefore = processLines(readLogcat(instrumentation), processId).count { fixed in it }
        val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        val aliasesBefore = keyStore.aliases().toList()
        val masterAlias = MasterKeys.getOrCreate(MasterKeys.AES256_GCM_SPEC)
        val storedValue = 37
        try {
            val legacyPrefs = EncryptedSharedPreferences.create(
                "fido2_settings", masterAlias, isolatedContext,
                EncryptedSharedPreferences.PrefKeyEncryptionScheme.AES256_SIV,
                EncryptedSharedPreferences.PrefValueEncryptionScheme.AES256_GCM,
            )
            assertTrue(legacyPrefs.edit().putInt("max_credential_count", 42).commit())
            val store = object : androidx.datastore.core.DataStore<UserPreferences> {
                override val data: Flow<UserPreferences> = flowOf(UserPreferences(maxCredentialCount = storedValue))
                override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences = throw IOException(marker)
            }
            assertEquals(storedValue, Fido2SettingsRepositoryImpl(isolatedContext, store).getMaxCredentialCount())
            assertTrue("failed migration must retain the legacy value", legacyPrefs.contains("max_credential_count"))
            val privateOutput = logFile.readText().drop(oldLength.toInt())
            assertTrue("fixed fallback diagnostic should reach the release private writer", fixed in privateOutput)
            assertFalse("write failure detail must not reach the private writer", marker in privateOutput)
            val processLogcat = processLines(readLogcat(instrumentation), processId)
            assertFalse("release writer routing must omit the warning from Logcat", processLogcat.drop(matchingBefore).any { fixed in it })
            assertFalse("write failure detail must not reach process Logcat", processLogcat.any { marker in it })
        } finally {
            isolatedContext.deleteSharedPreferences("fido2_settings")
            if (masterAlias !in aliasesBefore && keyStore.containsAlias(masterAlias)) keyStore.deleteEntry(masterAlias)
            assertEquals("only a test-created master key may be removed", aliasesBefore.toSet(), keyStore.aliases().toList().toSet())
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return android.os.ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
    private fun processLines(output: String, processId: String): List<String> = output.lineSequence().filter { " $processId " in it }.toList()
}
