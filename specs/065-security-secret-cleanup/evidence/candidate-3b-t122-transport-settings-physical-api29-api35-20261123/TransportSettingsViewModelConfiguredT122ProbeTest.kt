package com.chimali.fido2.presentation.viewmodel

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import androidx.lifecycle.ViewModelStore
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.data.transport.ProcessTransportSelection
import com.chimali.fido2.domain.repository.BluetoothTransportMode
import com.chimali.fido2.domain.repository.Fido2SettingsRepository
import com.chimali.fido2.domain.repository.ProcessTransportState
import com.chimali.fido2.domain.repository.TransportAvailability
import com.chimali.fido2.domain.repository.TransportPreference
import com.chimali.fido2.domain.repository.TransportPreferenceResult
import com.chimali.fido2.domain.repository.TransportSaveResult
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.flow.MutableStateFlow
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.IOException

class TransportSettingsViewModelConfiguredT122ProbeTest {
    @Test
    fun readExceptionUsesFixedConfiguredDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "SEC065_T122_TRANSPORT_READ_EXCEPTION_MARKER_912E"
        val settings = ProbeSettingsRepository(read = { throw IOException(marker) })
        val (store, viewModel) = createViewModel(instrumentation, settings)
        try {
            assertTrue("read failure should update settings state", awaitCondition { viewModel.state.value.readError == "read_failed" })
            assertDiagnostic(instrumentation, "TransportSettingsViewModel: Failed to read transport settings", marker)
        } finally {
            instrumentation.runOnMainSync { store.clear() }
            Logger.setMinSeverity(originalSeverity)
        }
    }

    @Test
    fun saveExceptionUsesFixedConfiguredDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "SEC065_T122_TRANSPORT_SAVE_EXCEPTION_MARKER_64A0"
        val settings = ProbeSettingsRepository(
            read = { TransportPreferenceResult.Success(TransportPreference(BluetoothTransportMode.FIDO_BLE, 0L)) },
            save = { throw IOException(marker) },
        )
        val (store, viewModel) = createViewModel(instrumentation, settings)
        try {
            assertTrue("initial read should finish", awaitCondition { !viewModel.state.value.isReading })
            instrumentation.runOnMainSync { viewModel.select(BluetoothTransportMode.CLASSIC_HID) }
            assertTrue("save failure should update settings state", awaitCondition { viewModel.state.value.saveError == "write_failed" })
            assertDiagnostic(instrumentation, "TransportSettingsViewModel: Failed to save transport settings", marker)
        } finally {
            instrumentation.runOnMainSync { store.clear() }
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun createViewModel(instrumentation: android.app.Instrumentation, settings: Fido2SettingsRepository): Pair<ViewModelStore, TransportSettingsViewModel> {
        val process = mockk<ProcessTransportSelection>()
        every { process.state } returns
            MutableStateFlow(ProcessTransportState(BluetoothTransportMode.FIDO_BLE, TransportAvailability.SelectedNotStarted))
        var viewModel: TransportSettingsViewModel? = null
        instrumentation.runOnMainSync { viewModel = TransportSettingsViewModel(settings, process) }
        val created = requireNotNull(viewModel)
        val store = ViewModelStore().apply { put("T122", created) }
        return store to created
    }

    private class ProbeSettingsRepository(
        private val read: suspend () -> TransportPreferenceResult,
        private val save: suspend (BluetoothTransportMode) -> TransportSaveResult = { mode ->
            TransportSaveResult.Success(TransportPreference(mode, 0L))
        },
    ) : Fido2SettingsRepository {
        override suspend fun getMaxCredentialCount(): Int = 50
        override suspend fun setMaxCredentialCount(count: Int) = Unit
        override suspend fun getTransportPreference(): TransportPreferenceResult = read()
        override suspend fun saveTransportPreference(mode: BluetoothTransportMode, epochMillis: Long): TransportSaveResult = save(mode)
    }

    private fun awaitCondition(condition: () -> Boolean): Boolean {
        val deadline = SystemClock.elapsedRealtime() + 5000L
        while (!condition() && SystemClock.elapsedRealtime() < deadline) SystemClock.sleep(25L)
        return condition()
    }

    private fun assertDiagnostic(instrumentation: android.app.Instrumentation, expected: String, marker: String) {
        val pid = Process.myPid().toString()
        val deadline = SystemClock.elapsedRealtime() + 5000L
        var output = readLogcat(instrumentation)
        while (output.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
            SystemClock.sleep(50L)
            output = readLogcat(instrumentation)
        }
        val processLines = output.lineSequence().filter { it.contains(" $pid ") }.toList()
        assertTrue("fixed diagnostic must reach configured Logcat", processLines.any { it.contains(expected) })
        assertFalse("synthetic exception marker must not reach Logcat", processLines.any { it.contains(marker) })
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
