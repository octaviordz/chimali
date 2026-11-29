package com.chimali.fido2.data.repository

import android.content.SharedPreferences
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.io.IOException
import java.security.GeneralSecurityException
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2SettingsLegacyAccessPhasesT122DeviceTest {
    @Test fun containsFailureUsesFixedFallbackAndInvalidatesCache() = checkFailure("contains", SecurityException("SEC065_T122_CONTAINS_DETAIL_20261123"), "SEC065_T122_CONTAINS_DETAIL_20261123")
    @Test fun legacyValueReadFailureUsesFixedFallbackAndInvalidatesCache() = checkFailure("read", GeneralSecurityException("SEC065_T122_READ_DETAIL_20261123"), "SEC065_T122_READ_DETAIL_20261123")
    @Test fun legacyRemovalCommitFailureUsesFixedFallbackAndInvalidatesCache() = checkFailure("remove", IOException("SEC065_T122_REMOVE_DETAIL_20261123"), "SEC065_T122_REMOVE_DETAIL_20261123")

    private fun checkFailure(phase: String, failure: Exception, marker: String) = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val fixed = "Failed to read legacy EncryptedSharedPreferences for FIDO2 settings — treating as missing"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val processId = android.os.Process.myPid().toString()
        val matchingBefore = processLines(readLogcat(instrumentation), processId).count { fixed in it }
        val preferences = FailurePreferences(phase, failure)
        val storedValue = 37
        var current = UserPreferences(maxCredentialCount = storedValue)
        val store = object : androidx.datastore.core.DataStore<UserPreferences> {
            override val data: Flow<UserPreferences> = flow { emit(current) }
            override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences {
                current = transform(current)
                return current
            }
        }
        val repository = Fido2SettingsRepositoryImpl(context, store)
        val cacheField = Fido2SettingsRepositoryImpl::class.java.getDeclaredField("cachedLegacyPrefs").apply { isAccessible = true }
        cacheField.set(repository, preferences)

        assertEquals(storedValue, repository.getMaxCredentialCount())
        assertNull("failed cached legacy preferences must be invalidated", cacheField.get(repository))
        if (phase == "remove") {
            assertEquals(42, current.maxCredentialCount)
            assertTrue("legacy key remains after failed commit", preferences.contains("max_credential_count"))
        }

        val privateOutput = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed fallback diagnostic should reach configured private writer", fixed in privateOutput)
        assertFalse("legacy preference failure detail must not reach private writer", marker in privateOutput)
        val processLogcat = processLines(readLogcat(instrumentation), processId)
        assertEquals("one new fixed fallback diagnostic should reach process Logcat", matchingBefore + 1, processLogcat.count { fixed in it })
        assertFalse("legacy preference failure detail must not reach process Logcat", processLogcat.any { marker in it })
    }

    private class FailurePreferences(private val phase: String, private val failure: Exception) : SharedPreferences {
        override fun getAll(): MutableMap<String, *> = mutableMapOf<String, Any>()
        override fun getString(key: String, defValue: String?): String? = defValue
        override fun getStringSet(key: String, defValues: MutableSet<String>?): MutableSet<String>? = defValues
        override fun getInt(key: String, defValue: Int): Int = if (phase == "read") throw failure else 42
        override fun getLong(key: String, defValue: Long): Long = defValue
        override fun getFloat(key: String, defValue: Float): Float = defValue
        override fun getBoolean(key: String, defValue: Boolean): Boolean = defValue
        override fun contains(key: String): Boolean = if (phase == "contains") throw failure else true
        override fun edit(): SharedPreferences.Editor = FailureEditor(phase, failure)
        override fun registerOnSharedPreferenceChangeListener(listener: SharedPreferences.OnSharedPreferenceChangeListener?) = Unit
        override fun unregisterOnSharedPreferenceChangeListener(listener: SharedPreferences.OnSharedPreferenceChangeListener?) = Unit
    }

    private class FailureEditor(private val phase: String, private val failure: Exception) : SharedPreferences.Editor {
        override fun putString(key: String, value: String?): SharedPreferences.Editor = this
        override fun putStringSet(key: String, values: MutableSet<String>?): SharedPreferences.Editor = this
        override fun putInt(key: String, value: Int): SharedPreferences.Editor = this
        override fun putLong(key: String, value: Long): SharedPreferences.Editor = this
        override fun putFloat(key: String, value: Float): SharedPreferences.Editor = this
        override fun putBoolean(key: String, value: Boolean): SharedPreferences.Editor = this
        override fun remove(key: String): SharedPreferences.Editor = this
        override fun clear(): SharedPreferences.Editor = this
        override fun commit(): Boolean = if (phase == "remove") throw failure else true
        override fun apply() = Unit
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return android.os.ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
    private fun processLines(output: String, processId: String): List<String> = output.lineSequence().filter { " $processId " in it }.toList()
}