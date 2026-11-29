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
import java.io.IOException
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class ProcessTransportSelectionActivationFailureConfiguredT122DeviceTest {
    @Test
    fun activationAndCleanupFailuresUseFixedConfiguredDiagnostics() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val activationMarker = "SEC065_T122_PROCESS_ACTIVATION_DETAIL_20261123"
        val thrownCleanupMarker = "SEC065_T122_PROCESS_CLEANUP_THROW_DETAIL_20261123"
        val reportedCleanupMarker = "SEC065_T122_PROCESS_CLEANUP_RESULT_DETAIL_20261123"
        val fixedActivation = "ProcessTransportSelection: Selected transport failed to start"
        val fixedThrownCleanup = "ProcessTransportSelection: Transport cleanup threw during activation failure"
        val fixedReportedCleanup = "ProcessTransportSelection: Transport cleanup reported failure"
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

        val throwCleanupTransport =
            object : Fido2Transport {
                override val connectionState: StateFlow<Fido2ConnectionState> =
                    MutableStateFlow(Fido2ConnectionState.Idle)

                override suspend fun connect(): Result<Unit> = throw IOException(activationMarker)

                override suspend fun connectDevice(macAddress: String): Result<Unit> = Result.success(Unit)

                override suspend fun disconnect(): Result<Unit> = throw IOException(thrownCleanupMarker)
            }
        val throwCleanupSelection = selection(settings, throwCleanupTransport)
        throwCleanupSelection.startSnapshot()
        awaitSnapshot(throwCleanupSelection)
        val thrownResult = throwCleanupSelection.connect()
        assertTrue("activation exception should fail selection", thrownResult.isFailure)
        assertEquals(activationMarker, thrownResult.exceptionOrNull()?.message)
        assertEquals(
            TransportAvailability.Unavailable(TransportUnavailableReason.StartupFailed),
            throwCleanupSelection.state.value.availability,
        )

        val reportCleanupTransport =
            object : Fido2Transport {
                override val connectionState: StateFlow<Fido2ConnectionState> =
                    MutableStateFlow(Fido2ConnectionState.Idle)

                override suspend fun connect(): Result<Unit> = Result.failure(IOException(reportedCleanupMarker))

                override suspend fun connectDevice(macAddress: String): Result<Unit> = Result.success(Unit)

                override suspend fun disconnect(): Result<Unit> = Result.failure(IOException(reportedCleanupMarker))
            }
        val reportCleanupSelection = selection(settings, reportCleanupTransport)
        reportCleanupSelection.startSnapshot()
        awaitSnapshot(reportCleanupSelection)
        val reportedResult = reportCleanupSelection.connect()
        assertTrue("failed transport result should fail selection", reportedResult.isFailure)
        assertEquals(
            TransportAvailability.Unavailable(TransportUnavailableReason.StartupFailed),
            reportCleanupSelection.state.value.availability,
        )

        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("activation diagnostic should reach private writer", fixedActivation in output)
        assertTrue("thrown cleanup diagnostic should reach private writer", fixedThrownCleanup in output)
        assertTrue("reported cleanup diagnostic should reach private writer", fixedReportedCleanup in output)
        assertFalse("activation exception detail must not reach private writer", activationMarker in output)
        assertFalse("cleanup exception detail must not reach private writer", thrownCleanupMarker in output)
        assertFalse("cleanup result detail must not reach private writer", reportedCleanupMarker in output)
    }

    private fun selection(
        settings: Fido2SettingsRepository,
        transport: Fido2Transport,
    ) =
        ProcessTransportSelection(
            settingsRepository = settings,
            capabilityChecker =
                object : BluetoothCapabilityChecker {
                    override fun checkCapability(mode: BluetoothTransportMode): CapabilityCheckResult =
                        CapabilityCheckResult.Supported
                },
            bleTransportFactory = { transport },
            classicTransportFactory = { error("unexpected HID transport construction") },
            coroutineScope = kotlinx.coroutines.CoroutineScope(kotlinx.coroutines.Dispatchers.Unconfined),
        )

    private suspend fun awaitSnapshot(selection: ProcessTransportSelection) {
        withTimeout(2_000) {
            while (selection.state.value.availability == TransportAvailability.Loading) delay(10)
        }
        assertNotNull(selection.state.value.processChoice)
    }
}
