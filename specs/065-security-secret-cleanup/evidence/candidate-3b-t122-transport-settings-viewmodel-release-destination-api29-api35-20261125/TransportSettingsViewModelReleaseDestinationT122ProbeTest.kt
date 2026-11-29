package com.chimali.security

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.lifecycle.ViewModelStore
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.data.transport.BluetoothCapabilityChecker
import com.chimali.fido2.data.transport.CapabilityCheckResult
import com.chimali.fido2.data.transport.ProcessTransportSelection
import com.chimali.fido2.domain.repository.BluetoothTransportMode
import com.chimali.fido2.domain.repository.Fido2SettingsRepository
import com.chimali.fido2.domain.repository.TransportPreference
import com.chimali.fido2.domain.repository.TransportPreferenceResult
import com.chimali.fido2.domain.repository.TransportSaveResult
import com.chimali.fido2.presentation.viewmodel.TransportSettingsViewModel
import java.io.File
import java.io.IOException
import java.io.RandomAccessFile
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class TransportSettingsViewModelReleaseDestinationT122ProbeTest {
    @Test
    fun readFailureUsesConfiguredPrivateWriterAndOmitsExceptionDetail() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val marker = "SEC065_T122_TRANSPORT_READ_RELEASE_${SystemClock.elapsedRealtime()}"
        val settings = ProbeSettingsRepository(read = { throw IOException(marker) })
        val processScope = CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)
        val process = createProcessSelection(StableSettingsRepository(), processScope)
        val store = ViewModelStore()
        try {
            assertPrivateDiagnostic(instrumentation, marker, "TransportSettingsViewModel: Failed to read transport settings") {
                val viewModel = TransportSettingsViewModel(settings, process)
                store.put("T122-read", viewModel)
                assertTrue("Synthetic read failure should produce read_failed state", awaitCondition { viewModel.state.value.readError == "read_failed" })
            }
        } finally {
            instrumentation.runOnMainSync { store.clear() }
            processScope.cancel()
        }
    }

    @Test
    fun saveFailureUsesConfiguredPrivateWriterAndOmitsExceptionDetail() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val marker = "SEC065_T122_TRANSPORT_SAVE_RELEASE_${SystemClock.elapsedRealtime()}"
        val processScope = CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)
        val process = createProcessSelection(StableSettingsRepository(), processScope)
        val store = ViewModelStore()
        val settings =
            ProbeSettingsRepository(
                read = { TransportPreferenceResult.Success(TransportPreference(BluetoothTransportMode.FIDO_BLE, 1L)) },
                save = { throw IOException(marker) },
            )
        try {
            process.startSnapshot()
            assertTrue("Synthetic process snapshot should resolve without starting a transport", awaitCondition { process.state.value.processChoice == BluetoothTransportMode.FIDO_BLE })
            assertPrivateDiagnostic(instrumentation, marker, "TransportSettingsViewModel: Failed to save transport settings") {
                val viewModel = TransportSettingsViewModel(settings, process)
                store.put("T122-save", viewModel)
                assertTrue("Initial settings read and process snapshot should finish", awaitCondition {
                    !viewModel.state.value.isReading &&
                        viewModel.state.value.processState.processChoice == BluetoothTransportMode.FIDO_BLE
                })
                instrumentation.runOnMainSync { viewModel.select(BluetoothTransportMode.CLASSIC_HID) }
                assertTrue("Synthetic save failure should produce write_failed state", awaitCondition { viewModel.state.value.saveError == "write_failed" })
            }
        } finally {
            instrumentation.runOnMainSync { store.clear() }
            processScope.cancel()
        }
    }

    private fun createProcessSelection(settings: Fido2SettingsRepository, scope: CoroutineScope): ProcessTransportSelection =
        ProcessTransportSelection(
            settingsRepository = settings,
            capabilityChecker = object : BluetoothCapabilityChecker {
                override fun checkCapability(mode: BluetoothTransportMode): CapabilityCheckResult = CapabilityCheckResult.Unknown
            },
            bleTransportFactory = { error("Synthetic test must not start BLE") },
            classicTransportFactory = { error("Synthetic test must not start HID") },
            coroutineScope = scope,
        )

    private fun assertPrivateDiagnostic(
        instrumentation: android.app.Instrumentation,
        marker: String,
        expected: String,
        action: () -> Unit,
    ) {
        val logFile = instrumentation.targetContext.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val pid = Process.myPid().toString()
        val before = countTargetMessage(readLogcat(instrumentation), pid, expected)
        action()
        val deadline = SystemClock.elapsedRealtime() + 5_000L
        var appended = readAppended(logFile, startingLength)
        var afterLogcat = readLogcat(instrumentation)
        while (!appended.contains(expected) && SystemClock.elapsedRealtime() < deadline) {
            SystemClock.sleep(50L)
            appended = readAppended(logFile, startingLength)
            afterLogcat = readLogcat(instrumentation)
        }
        assertTrue("Fixed ViewModel diagnostic should reach configured private output", appended.contains(expected))
        assertFalse("Synthetic exception detail must not reach private output", appended.contains(marker))
        assertFalse("Synthetic exception detail must not reach target Logcat", afterLogcat.contains(marker))
        assertEquals("DiagnosticRelease should not emit this message to target Logcat", before, countTargetMessage(afterLogcat, pid, expected))
    }

    private fun awaitCondition(condition: () -> Boolean): Boolean {
        val deadline = SystemClock.elapsedRealtime() + 5_000L
        while (!condition() && SystemClock.elapsedRealtime() < deadline) SystemClock.sleep(25L)
        return condition()
    }

    private fun readAppended(file: File, startingLength: Long): String {
        if (!file.exists()) return ""
        val offset = if (file.length() < startingLength) 0L else startingLength
        return RandomAccessFile(file, "r").use { input ->
            input.seek(offset)
            ByteArray((input.length() - offset).toInt()).also(input::readFully).decodeToString()
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun countTargetMessage(logcat: String, pid: String, message: String): Int =
        logcat.lineSequence().count { it.contains(" $pid ") && it.contains(message) }

    private class ProbeSettingsRepository(
        private val read: suspend () -> TransportPreferenceResult,
        private val save: suspend (BluetoothTransportMode) -> TransportSaveResult = { mode ->
            TransportSaveResult.Success(TransportPreference(mode, 2L))
        },
    ) : Fido2SettingsRepository {
        override suspend fun getMaxCredentialCount(): Int = 50
        override suspend fun setMaxCredentialCount(count: Int) = Unit
        override suspend fun getTransportPreference(): TransportPreferenceResult = read()
        override suspend fun saveTransportPreference(mode: BluetoothTransportMode, epochMillis: Long): TransportSaveResult = save(mode)
    }

    private class StableSettingsRepository : Fido2SettingsRepository {
        override suspend fun getMaxCredentialCount(): Int = 50
        override suspend fun setMaxCredentialCount(count: Int) = Unit
        override suspend fun getTransportPreference(): TransportPreferenceResult =
            TransportPreferenceResult.Success(TransportPreference(BluetoothTransportMode.FIDO_BLE, 1L))
        override suspend fun saveTransportPreference(mode: BluetoothTransportMode, epochMillis: Long): TransportSaveResult =
            TransportSaveResult.Success(TransportPreference(mode, epochMillis))
    }
}
