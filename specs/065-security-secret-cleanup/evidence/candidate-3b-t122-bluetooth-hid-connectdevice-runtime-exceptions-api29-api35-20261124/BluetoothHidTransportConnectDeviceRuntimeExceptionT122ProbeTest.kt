package com.chimali.fido2.data.transport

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
import io.mockk.every
import io.mockk.mockk
import java.io.File
import java.io.RandomAccessFile
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.currentCoroutineContext
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.isActive
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportConnectDeviceRuntimeExceptionT122ProbeTest {
    @Test
    fun hostConnectIllegalStateEmitsFixedConfiguredDiagnostics() = runBlocking {
        verifyHostConnectFailure(IllegalStateException("SEC065_T122_HOST_STATE_MARKER_20261124"))
    }

    @Test
    fun hostConnectIllegalArgumentEmitsFixedConfiguredDiagnostics() = runBlocking {
        verifyHostConnectFailure(IllegalArgumentException("SEC065_T122_HOST_ARGUMENT_MARKER_20261124"))
    }

    @Test
    fun hostConnectCancellationIsConvertedToFailureAndNotPropagated() = runBlocking {
        verifyHostConnectFailure(
            CancellationException("SEC065_T122_HOST_CANCELLATION_MARKER_20261124"),
            assertCoroutineRemainsActive = true,
        )
    }

    private suspend fun verifyHostConnectFailure(
        failure: RuntimeException,
        assertCoroutineRemainsActive: Boolean = false,
    ) {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = failure.message ?: error("probe marker missing")
        Fido2Initializer.init(context)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L

        val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
        val connected = HidConnectionState.Connected(mockk(relaxed = true))
        every { wrapper.connectionState } returns MutableStateFlow(connected)
        every { wrapper.sessionSnapshot() } returns (1L to connected)
        every { wrapper.sessionGeneration() } returns 1L
        every { wrapper.connect(any<String>()) } throws failure
        val transport = createTransport(wrapper)

        try {
            val result = transport.connectDevice("AA:BB:CC:DD:EE:FF")
            assertTrue("host connection should fail", result.isFailure)
            assertSame("returned failure should preserve the thrown error", failure, result.exceptionOrNull())
            if (assertCoroutineRemainsActive) {
                assertTrue("CancellationException was propagated instead of converted to Result.failure", currentCoroutineContext().isActive)
            }

            val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
            var appended = readAppended(logFile, startingLength)
            while ((!appended.contains("Bluetooth HID host connection failed") && !appended.contains("Bluetooth HID host connection request was invalid")) && System.nanoTime() < deadline) {
                Thread.sleep(50)
                appended = readAppended(logFile, startingLength)
            }
            val expected = if (failure is IllegalArgumentException) "Bluetooth HID host connection request was invalid" else "Bluetooth HID host connection failed"
            assertTrue("fixed host diagnostic was absent from configured private output", appended.contains(expected))
            assertFalse("synthetic exception marker reached configured private output", appended.contains(marker))

            val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
            val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
            assertTrue("fixed host diagnostic was absent from process Logcat", logcat.contains(expected))
            assertFalse("synthetic exception marker reached process Logcat", logcat.contains(marker))
            Log.i("T122ProbeEvidence", "private-writer: ${appended.lineSequence().filter { it.contains(expected) }.joinToString(" | ")}")
            Log.i("T122ProbeEvidence", "product-logcat: ${logcat.lineSequence().filter { it.contains(expected) }.joinToString(" | ")}")
        } finally {
            Logger.setLogWriters(emptyList())
        }
    }

    private fun createTransport(wrapper: BluetoothHidDeviceWrapper) =
        BluetoothHidTransportImpl(
            hidWrapper = wrapper,
            hidReportParser = HidReportParser(),
            makeCredentialHandler = mockk<Ctap2MakeCredentialHandler>(relaxed = true),
            getAssertionHandler = mockk<Ctap2GetAssertionHandler>(relaxed = true),
            responseBuilder = mockk<Ctap2ResponseBuilder>(relaxed = true),
            authenticatorInfoProvider = mockk<AuthenticatorInfoProvider>(relaxed = true),
            fido2EventBus = Fido2EventBus(),
            pairedDeviceEventCoordinator = mockk<PairedDeviceEventCoordinator>(relaxed = true),
            userVerificationService = mockk<UserVerificationService>(relaxed = true),
            masterSeedProvider = mockk<MasterSeedProvider>(relaxed = true),
        )

    private fun readAppended(file: File, originalLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < originalLength) 0L else originalLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }
}
