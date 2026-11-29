package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.domain.repository.BluetoothTransportMode
import com.chimali.fido2.domain.repository.Fido2SettingsRepository
import com.chimali.fido2.domain.repository.TransportAvailability
import com.chimali.fido2.domain.repository.TransportPreference
import com.chimali.fido2.domain.repository.TransportPreferenceResult
import com.chimali.fido2.domain.repository.TransportSaveResult
import com.chimali.fido2.domain.repository.TransportUnavailableReason
import java.io.File
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class ProcessTransportSelectionSnapshotTimeoutConfiguredT122DeviceTest {
    @Test
    fun snapshotTimeoutUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val fixed = "ProcessTransportSelection: Initial preference snapshot timed out"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val settings =
            object : Fido2SettingsRepository {
                override suspend fun getMaxCredentialCount(): Int = 100

                override suspend fun setMaxCredentialCount(count: Int) = Unit

                override fun observeTransportPreference(): Flow<TransportPreferenceResult> = flowOf(TransportPreferenceResult.ReadError)

                override suspend fun getTransportPreference(): TransportPreferenceResult {
                    delay(5_000)
                    return TransportPreferenceResult.Success(TransportPreference(BluetoothTransportMode.FIDO_BLE, 0L))
                }

                override suspend fun saveTransportPreference(
                    transportCode: String,
                    epochMillis: Long,
                ): TransportSaveResult =
                    TransportSaveResult.Success(TransportPreference(BluetoothTransportMode.FIDO_BLE, epochMillis))
            }
        var factoryCalled = false
        val selection =
            ProcessTransportSelection(
                settingsRepository = settings,
                capabilityChecker =
                    object : BluetoothCapabilityChecker {
                        override fun checkCapability(mode: BluetoothTransportMode): CapabilityCheckResult =
                            CapabilityCheckResult.Supported
                    },
                bleTransportFactory = { factoryCalled = true; error("unexpected BLE transport construction") },
                classicTransportFactory = { factoryCalled = true; error("unexpected HID transport construction") },
                coroutineScope = this,
                snapshotTimeoutMs = 50L,
            )

        selection.startSnapshot()
        withTimeout(2_000) {
            while (selection.state.value.availability == TransportAvailability.Loading) delay(10)
        }

        assertEquals(
            TransportAvailability.Unavailable(TransportUnavailableReason.InitializationTimeout),
            selection.state.value.availability,
        )
        assertFalse("snapshot timeout must not construct a transport", factoryCalled)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed timeout diagnostic should reach private writer", fixed in output)
        selection.close()
    }
}
