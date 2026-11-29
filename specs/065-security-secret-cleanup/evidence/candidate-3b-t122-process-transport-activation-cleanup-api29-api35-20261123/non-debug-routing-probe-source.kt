package com.chimali.fido2.data.transport

import android.content.pm.ApplicationInfo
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
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class ProcessTransportSelectionActivationTimeoutConfiguredT122DeviceTest {
    @Test
    fun activationTimeoutUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        val appInfo = (appContext.applicationContext as android.app.Application).applicationInfo
        appInfo.flags = appInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE.inv()
        assertFalse("probe must select non-debug logging", com.chimali.core.common.isDebug)
        Fido2Initializer.init(appContext)

        val fixed = "ProcessTransportSelection: Selected transport startup timed out"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val settings =
            object : Fido2SettingsRepository {
                override suspend fun getMaxCredentialCount(): Int = 100

                override suspend fun setMaxCredentialCount(count: Int) = Unit

                override fun observeTransportPreference(): Flow<TransportPreferenceResult> = flowOf(TransportPreferenceResult.ReadError)

                override suspend fun getTransportPreference(): TransportPreferenceResult =
                    TransportPreferenceResult.Success(TransportPreference(BluetoothTransportMode.FIDO_BLE, 0L))

                override suspend fun saveTransportPreference(
                    transportCode: String,
                    epochMillis: Long,
                ): TransportSaveResult =
                    TransportSaveResult.Success(TransportPreference(BluetoothTransportMode.FIDO_BLE, epochMillis))
            }
        val slowTransport =
            object : Fido2Transport {
                override val connectionState: StateFlow<Fido2ConnectionState> =
                    MutableStateFlow(Fido2ConnectionState.Idle)

                override suspend fun connect(): Result<Unit> {
                    delay(5_000)
                    return Result.success(Unit)
                }

                override suspend fun connectDevice(macAddress: String): Result<Unit> = Result.success(Unit)

                override suspend fun disconnect(): Result<Unit> = Result.success(Unit)
            }
        val selection =
            ProcessTransportSelection(
                settingsRepository = settings,
                capabilityChecker =
                    object : BluetoothCapabilityChecker {
                        override fun checkCapability(mode: BluetoothTransportMode): CapabilityCheckResult =
                            CapabilityCheckResult.Supported
                    },
                bleTransportFactory = { slowTransport },
                classicTransportFactory = { error("unexpected HID transport construction") },
                coroutineScope = CoroutineScope(Dispatchers.Unconfined),
                activationTimeoutMs = 50L,
            )

        selection.startSnapshot()
        withTimeout(2_000) {
            while (selection.state.value.availability == TransportAvailability.Loading) delay(10)
        }
        val result = selection.connect()

        assertTrue("activation deadline should fail selection", result.isFailure)
        assertEquals(
            TransportAvailability.Unavailable(TransportUnavailableReason.InitializationTimeout),
            selection.state.value.availability,
        )
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed activation-timeout diagnostic should reach private writer", fixed in output)
    }
}
