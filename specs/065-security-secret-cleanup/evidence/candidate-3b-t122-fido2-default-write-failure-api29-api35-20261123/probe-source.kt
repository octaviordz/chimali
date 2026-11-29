package com.chimali.fido2.data.repository

import android.content.SharedPreferences
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.io.IOException
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertSame
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2SettingsDefaultWriteFailureT122DeviceTest {
    @Test fun defaultCountWriteFailurePropagatesWithoutDiagnosticOutput() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_DEFAULT_WRITE_DETAIL_20261123"
        val fixed = "Failed to read legacy EncryptedSharedPreferences for FIDO2 settings — treating as missing"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val processId = android.os.Process.myPid().toString()
        val matchingBefore = processLines(readLogcat(instrumentation), processId).count { fixed in it }
        val preferences = EmptyLegacyPreferences()
        val store = object : androidx.datastore.core.DataStore<UserPreferences> {
            override val data: Flow<UserPreferences> = flowOf(UserPreferences(maxCredentialCount = 0))
            override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences = throw IOException(marker)
        }
        val repository = Fido2SettingsRepositoryImpl(context, store)
        val cacheField = Fido2SettingsRepositoryImpl::class.java.getDeclaredField("cachedLegacyPrefs").apply { isAccessible = true }
        cacheField.set(repository, preferences)
        var observed: IOException? = null
        try { repository.getMaxCredentialCount() } catch (failure: IOException) { observed = failure }
        assertEquals("the default-write exception must propagate unchanged", marker, observed?.message)
        assertSame("successful legacy lookup remains cached because only the later default write failed", preferences, cacheField.get(repository))
        val privateOutput = if (logFile.isFile) logFile.readText().drop(oldLength.toInt()) else ""
        assertFalse("default DataStore write detail must not reach the private writer", marker in privateOutput)
        assertFalse("legacy-open fallback warning must not be emitted", fixed in privateOutput)
        val processLogcat = processLines(readLogcat(instrumentation), processId)
        assertFalse("default DataStore write detail must not reach process Logcat", processLogcat.any { marker in it })
        assertEquals("legacy-open warning count must remain unchanged", matchingBefore, processLogcat.count { fixed in it })
    }

    private class EmptyLegacyPreferences : SharedPreferences {
        override fun getAll(): MutableMap<String, *> = mutableMapOf<String, Any>()
        override fun getString(key: String, defValue: String?): String? = defValue
        override fun getStringSet(key: String, defValues: MutableSet<String>?): MutableSet<String>? = defValues
        override fun getInt(key: String, defValue: Int): Int = defValue
        override fun getLong(key: String, defValue: Long): Long = defValue
        override fun getFloat(key: String, defValue: Float): Float = defValue
        override fun getBoolean(key: String, defValue: Boolean): Boolean = defValue
        override fun contains(key: String): Boolean = false
        override fun edit(): SharedPreferences.Editor = throw AssertionError("no edit expected")
        override fun registerOnSharedPreferenceChangeListener(listener: SharedPreferences.OnSharedPreferenceChangeListener?) = Unit
        override fun unregisterOnSharedPreferenceChangeListener(listener: SharedPreferences.OnSharedPreferenceChangeListener?) = Unit
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return android.os.ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
    private fun processLines(output: String, processId: String): List<String> = output.lineSequence().filter { " $processId " in it }.toList()
}