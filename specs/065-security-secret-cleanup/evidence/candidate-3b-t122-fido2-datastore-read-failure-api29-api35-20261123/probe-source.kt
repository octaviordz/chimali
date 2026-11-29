package com.chimali.fido2.data.repository

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.io.IOException
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2SettingsDataStoreReadFailureT122DeviceTest {
    @Test fun dataStoreReadFailurePropagatesWithoutLoggingFailureDetails() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val marker = "SEC065_T122_DATASTORE_READ_DETAIL_20261123"
        val fixed = "Failed to read legacy EncryptedSharedPreferences for FIDO2 settings — treating as missing"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val processId = android.os.Process.myPid().toString()
        val logcatBefore = processLines(readLogcat(instrumentation), processId)
        val matchingBefore = logcatBefore.count { fixed in it }
        val store = object : androidx.datastore.core.DataStore<UserPreferences> {
            override val data: Flow<UserPreferences> = flow { throw IOException(marker) }
            override suspend fun updateData(transform: suspend (UserPreferences) -> UserPreferences): UserPreferences = error("not expected")
        }
        var observed: IOException? = null
        try {
            Fido2SettingsRepositoryImpl(context, store).getMaxCredentialCount()
        } catch (failure: IOException) {
            observed = failure
        }
        assertEquals("the original synthetic DataStore read failure should propagate unchanged", marker, observed?.message)
        val privateOutput = if (logFile.isFile) logFile.readText().drop(oldLength.toInt()) else ""
        assertFalse("DataStore read failure detail must not reach the configured private writer", marker in privateOutput)
        assertFalse("legacy-open fallback warning should not be emitted when DataStore fails first", fixed in privateOutput)
        val processLogcat = processLines(readLogcat(instrumentation), processId)
        assertFalse("DataStore read failure detail must not reach process Logcat", processLogcat.any { marker in it })
        assertEquals("no legacy-open fallback warning should be emitted", matchingBefore, processLogcat.count { fixed in it })
        assertTrue("the failure must be observed", observed != null)
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return android.os.ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
    private fun processLines(output: String, processId: String): List<String> = output.lineSequence().filter { " $processId " in it }.toList()
}