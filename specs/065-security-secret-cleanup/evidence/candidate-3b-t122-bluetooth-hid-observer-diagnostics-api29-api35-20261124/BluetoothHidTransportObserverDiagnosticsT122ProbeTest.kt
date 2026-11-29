package com.chimali.fido2.data.transport

import android.app.Instrumentation
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import com.chimali.core.events.Fido2EventBus
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import com.chimali.fido2.bluetooth.HidConnectionState
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.domain.coordinator.PairedDeviceEventCoordinator
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import com.chimali.fido2.domain.service.UserVerificationService
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.io.File
import java.io.RandomAccessFile
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.channels.Channel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportObserverDiagnosticsT122ProbeTest {
    @Test
    fun observerEmitsFixedStateAndPrewarmFailureDiagnostics() {
        runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_PREWARM_CAUSE_MARKER_20261124"
        Fido2Initializer.init(context)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L

        val state = MutableStateFlow<HidConnectionState>(HidConnectionState.Idle)
        val reports = Channel<com.chimali.fido2.bluetooth.IncomingHidReport>(Channel.UNLIMITED)
        val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
        every { wrapper.connectionState } returns state
        every { wrapper.sessionSnapshot() } returns (0L to HidConnectionState.Idle)
        every { wrapper.sessionGeneration() } returns 0L
        every { wrapper.incomingReports } returns reports
        val userVerificationService = mockk<UserVerificationService>(relaxed = true)
        coEvery { userVerificationService.getUserVerificationAvailability() } throws IllegalStateException(marker)
        val transport = createTransport(wrapper, userVerificationService)

        try {
            transport.startTransportWorkersForTest()
            awaitProcessLogcat(instrumentation, "HID transport idle")
            state.value = HidConnectionState.Advertising
            awaitProcessLogcat(instrumentation, "Advertising for host connections")
            state.value = HidConnectionState.Error(marker)
            awaitPrivateLog(logFile, startingLength, "Bluetooth HID connection entered an error state")
            state.value = HidConnectionState.Connected(mockk(relaxed = true))
            val appended = awaitPrivateLog(logFile, startingLength, "Biometric availability pre-warm failed")

            val expectedLogcat = listOf(
                "HID transport idle",
                "Advertising for host connections",
                "Bluetooth HID connection entered an error state",
                "Bluetooth HID host connected",
                "Biometric availability pre-warm failed",
            )
            val expectedPrivate = listOf(
                "Bluetooth HID connection entered an error state",
                "Bluetooth HID host connected",
                "Biometric availability pre-warm failed",
            )
            expectedPrivate.forEach { assertTrue("fixed private diagnostic missing: $it", appended.contains(it)) }
            assertFalse("synthetic state/error marker reached configured private output", appended.contains(marker))

            val logcat = readProcessLogcat(instrumentation)
            expectedLogcat.forEach { assertTrue("fixed process Logcat diagnostic missing: $it", logcat.contains(it)) }
            assertFalse("synthetic state/error marker reached process Logcat", logcat.contains(marker))
            Log.i("T122ProbeEvidence", "private-writer: ${appended.lineSequence().filter { line -> expectedPrivate.any(line::contains) }.joinToString(" | ")}")
            Log.i("T122ProbeEvidence", "product-logcat: ${logcat.lineSequence().filter { line -> expectedLogcat.any(line::contains) }.joinToString(" | ")}")
        } finally {
            transport.disconnect()
            reports.cancel()
            Logger.setLogWriters(emptyList())
        }
        }
    }

    private fun createTransport(
        wrapper: BluetoothHidDeviceWrapper,
        userVerificationService: UserVerificationService,
    ) =
        BluetoothHidTransportImpl(
            hidWrapper = wrapper,
            hidReportParser = HidReportParser(),
            makeCredentialHandler = mockk<Ctap2MakeCredentialHandler>(relaxed = true),
            getAssertionHandler = mockk<Ctap2GetAssertionHandler>(relaxed = true),
            responseBuilder = mockk<Ctap2ResponseBuilder>(relaxed = true),
            authenticatorInfoProvider = mockk<AuthenticatorInfoProvider>(relaxed = true),
            fido2EventBus = Fido2EventBus(),
            pairedDeviceEventCoordinator = mockk<PairedDeviceEventCoordinator>(relaxed = true),
            userVerificationService = userVerificationService,
            masterSeedProvider = mockk<MasterSeedProvider>(relaxed = true),
        )

    private suspend fun awaitPrivateLog(
        file: File,
        originalLength: Long,
        expected: String,
    ): String {
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
        var appended = readAppended(file, originalLength)
        while (!appended.contains(expected) && System.nanoTime() < deadline) {
            kotlinx.coroutines.delay(50)
            appended = readAppended(file, originalLength)
        }
        assertTrue("configured private diagnostic timed out: $expected", appended.contains(expected))
        return appended
    }

    private suspend fun awaitProcessLogcat(
        instrumentation: Instrumentation,
        expected: String,
    ) {
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
        var logcat = readProcessLogcat(instrumentation)
        while (!logcat.contains(expected) && System.nanoTime() < deadline) {
            kotlinx.coroutines.delay(100)
            logcat = readProcessLogcat(instrumentation)
        }
        assertTrue("process Logcat diagnostic timed out: $expected", logcat.contains(expected))
    }

    private fun readProcessLogcat(instrumentation: Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun readAppended(file: File, originalLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < originalLength) 0L else originalLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }
}
