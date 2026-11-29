package com.chimali.security

import android.app.Instrumentation
import android.content.pm.ApplicationInfo
import android.os.ParcelFileDescriptor
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.data.transport.BluetoothCapabilityChecker
import com.chimali.fido2.data.transport.CapabilityCheckResult
import com.chimali.fido2.data.transport.Fido2ConnectionState
import com.chimali.fido2.data.transport.Fido2Transport
import com.chimali.fido2.data.transport.ProcessTransportSelection
import com.chimali.fido2.domain.repository.BluetoothTransportMode
import com.chimali.fido2.domain.repository.Fido2SettingsRepository
import com.chimali.fido2.domain.repository.TransportAvailability
import com.chimali.fido2.domain.repository.TransportPreference
import com.chimali.fido2.domain.repository.TransportPreferenceResult
import com.chimali.fido2.domain.repository.TransportUnavailableReason
import java.io.File
import java.io.IOException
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
class ProcessTransportSelectionDiagnosticReleaseTest {
    @Test
    fun activationFailureUsesConfiguredReleasePrivateWriterOnly() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        assertFalse(
            "diagnosticRelease target must not be debuggable",
            context.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE != 0,
        )

        val marker = "SEC065_T122_RELEASE_SELECTION_DETAIL_20261123"
        val fixed = "ProcessTransportSelection: Selected transport failed to start"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val beforeLogcatCount = instrumentation.countLogcat(fixed)
        val settings =
            object : Fido2SettingsRepository {
                override suspend fun getMaxCredentialCount(): Int = 100

                override suspend fun setMaxCredentialCount(count: Int) = Unit

                override fun observeTransportPreference(): Flow<TransportPreferenceResult> =
                    flowOf(TransportPreferenceResult.ReadError)

                override suspend fun getTransportPreference(): TransportPreferenceResult =
                    TransportPreferenceResult.Success(TransportPreference(BluetoothTransportMode.FIDO_BLE, 0L))
            }
        val transport =
            object : Fido2Transport {
                override val connectionState: StateFlow<Fido2ConnectionState> =
                    MutableStateFlow(Fido2ConnectionState.Idle)

                override suspend fun connect(): Result<Unit> = throw IOException(marker)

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
                bleTransportFactory = { transport },
                classicTransportFactory = { error("unexpected HID transport construction") },
                coroutineScope = CoroutineScope(Dispatchers.Unconfined),
            )

        selection.startSnapshot()
        withTimeout(2_000) {
            while (selection.state.value.availability == TransportAvailability.Loading) delay(10)
        }
        val result = selection.connect()
        assertTrue("synthetic transport failure should be returned", result.isFailure)
        assertEquals(
            TransportAvailability.Unavailable(TransportUnavailableReason.StartupFailed),
            selection.state.value.availability,
        )
        val output = logFile.readFrom(if (logFile.length() < oldLength) 0 else oldLength)
        assertTrue("fixed diagnostic must reach the release-configured private writer", fixed in output)
        assertFalse("synthetic exception detail must not reach the private writer", marker in output)
        assertEquals("release path must not emit the FIDO diagnostic to Logcat", beforeLogcatCount, instrumentation.countLogcat(fixed))
    }

    private fun Instrumentation.countLogcat(message: String): Int {
        val descriptor = uiAutomation.executeShellCommand("logcat -d -t 500 -v brief -s Fido2:*")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().useLines { lines ->
            lines.count { message in it }
        }
    }

    private fun File.readFrom(offset: Long): String {
        if (!isFile || length() <= offset) return ""
        return readText().drop(offset.toInt())
    }
}
