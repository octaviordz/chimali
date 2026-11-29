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
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportMalformedReportT122ProbeTest {
    @Test
    fun malformedReportLogsFixedFailureWithoutRawBytes() {
        runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val markerBytes = byteArrayOf(0x53, 0x45, 0x43, 0x30, 0x36, 0x35)
        val markerHex = "534543303635"
        val malformedReport = ByteArray(61).also { markerBytes.copyInto(it, 17) }
        Fido2Initializer.init(context)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L

        val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
        every { wrapper.connectionState } returns MutableStateFlow(HidConnectionState.Idle)
        every { wrapper.sessionSnapshot() } returns (0L to HidConnectionState.Idle)
        every { wrapper.sessionGeneration() } returns 0L
        val transport = createTransport(wrapper)

        try {
            transport.processReport(malformedReport, 0L)
            val privateOutput = awaitPrivateFailure(logFile, startingLength)
            val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
            val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
            assertTrue("fixed parser-failure label missing from private output", privateOutput.contains("Bluetooth HID report parsing failed"))
            assertTrue("fixed parser-failure label missing from process Logcat", logcat.contains("Bluetooth HID report parsing failed"))
            assertFalse("raw malformed bytes reached private output", privateOutput.contains(markerHex))
            assertFalse("raw malformed bytes reached process Logcat", logcat.contains(markerHex))
            Log.i("T122ProbeEvidence", "private-writer: ${privateOutput.lineSequence().filter { it.contains("Bluetooth HID report parsing failed") }.joinToString(" | ")}")
            Log.i("T122ProbeEvidence", "product-logcat: ${logcat.lineSequence().filter { it.contains("Bluetooth HID report parsing failed") }.joinToString(" | ")}")
        } finally {
            malformedReport.fill(0)
            markerBytes.fill(0)
            transport.disconnect()
            Logger.setLogWriters(emptyList())
        }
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

    private suspend fun awaitPrivateFailure(file: File, originalLength: Long): String {
        val expected = "Bluetooth HID report parsing failed"
        val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
        var appended = readAppended(file, originalLength)
        while (!appended.contains(expected) && System.nanoTime() < deadline) {
            kotlinx.coroutines.delay(50)
            appended = readAppended(file, originalLength)
        }
        assertTrue("configured private diagnostic timed out", appended.contains(expected))
        return appended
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
