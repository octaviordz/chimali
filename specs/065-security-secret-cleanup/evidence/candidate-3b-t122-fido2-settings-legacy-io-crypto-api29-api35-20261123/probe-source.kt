package com.chimali.fido2.data.repository

import android.content.ContextWrapper
import android.content.SharedPreferences
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import androidx.security.crypto.MasterKeys
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.io.IOException
import java.security.GeneralSecurityException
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
class Fido2SettingsLegacyReadConfiguredT122DeviceTest {
    @Test fun ioFailureLogsOnlyTheFixedFallbackDiagnostic() = checkFailure(IOException("SEC065_T122_LEGACY_IO_DETAIL_20261123"), "SEC065_T122_LEGACY_IO_DETAIL_20261123")
    @Test fun generalSecurityFailureLogsOnlyTheFixedFallbackDiagnostic() = checkFailure(GeneralSecurityException("SEC065_T122_LEGACY_CRYPTO_DETAIL_20261123"), "SEC065_T122_LEGACY_CRYPTO_DETAIL_20261123")

    private fun checkFailure(failure: Exception, marker: String) = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val fixed = "Failed to read legacy EncryptedSharedPreferences for FIDO2 settings — treating as missing"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val processId = android.os.Process.myPid().toString()
        val matchingBefore = processLines(readLogcat(instrumentation), processId).count { fixed in it }
        val alias = "sec065_t122_legacy_${System.currentTimeMillis()}"
        val keySpec = KeyGenParameterSpec.Builder(alias, KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
            .setBlockModes(KeyProperties.BLOCK_MODE_GCM).setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE).setKeySize(256).build()
        val keyStore = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        try {
            MasterKeys.getOrCreate(keySpec)
            val blockedContext = object : ContextWrapper(context) {
                override fun getSharedPreferences(name: String, mode: Int): SharedPreferences {
                    if (name == "fido2_settings") throw failure
                    return super.getSharedPreferences(name, mode)
                }
            }
            val storedCount = 37
            val store = object : androidx.datastore.core.DataStore<UserPreferences> {
                override val data: Flow<UserPreferences> = flowOf(UserPreferences(maxCredentialCount = storedCount))
                override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences = transform(UserPreferences(maxCredentialCount = storedCount))
            }
            assertEquals(storedCount, Fido2SettingsRepositoryImpl(blockedContext, store).getMaxCredentialCount())
            val privateOutput = logFile.readText().drop(oldLength.toInt())
            assertTrue("fixed warning should reach private writer", fixed in privateOutput)
            assertFalse("exception detail must not reach private writer", marker in privateOutput)
            val processLogcat = processLines(readLogcat(instrumentation), processId)
            assertEquals("one new fixed warning should reach process Logcat", matchingBefore + 1, processLogcat.count { fixed in it })
            assertFalse("exception detail must not reach process Logcat", processLogcat.any { marker in it })
        } finally {
            if (keyStore.containsAlias(alias)) keyStore.deleteEntry(alias)
            assertFalse("synthetic AndroidKeyStore alias must be removed", keyStore.containsAlias(alias))
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return android.os.ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
    private fun processLines(output: String, processId: String): List<String> = output.lineSequence().filter { " $processId " in it }.toList()
}