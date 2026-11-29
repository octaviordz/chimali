package com.chimali.fido2.data.repository

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.datastore.core.DataStore
import com.chimali.core.common.datastore.UserPreferences
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.domain.repository.TransportSaveResult
import java.io.File
import java.io.IOException
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flowOf
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class Fido2SettingsRepositoryConfiguredT122DeviceTest {
    @Test
    fun datastoreWriteFailureUsesFixedConfiguredDiagnostic() {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_FIDO2_SETTINGS_WRITE_DETAIL_20261123"
        val fixed = "Failed to update transport preference"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val initial =
            UserPreferences(
                bluetoothTransport = "fido_ble",
                bluetoothTransportSelectedAtEpochMillis = 100L,
            )
        val dataStore =
            object : DataStore<UserPreferences> {
                override val data: Flow<UserPreferences> = flowOf(initial)

                override suspend fun updateData(transform: suspend (t: UserPreferences) -> UserPreferences): UserPreferences {
                    throw IOException(marker)
                }
            }
        val repository = Fido2SettingsRepositoryImpl(appContext, dataStore)

        val result = kotlinx.coroutines.runBlocking { repository.saveTransportPreference("classic_hid", 200L) }

        assertEquals(TransportSaveResult.WriteError, result)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed write diagnostic should reach private writer", fixed in output)
        assertFalse("DataStore exception detail must not reach private writer", marker in output)
        assertFalse("transport code must not reach private writer", "classic_hid" in output)
    }
}
