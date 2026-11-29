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
import com.chimali.fido2.bluetooth.CTAPHID_CANCEL
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import com.chimali.fido2.bluetooth.CtapHidMessage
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
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportReportDiagnosticT122ProbeTest {
    @Test
    fun completedCancelReportLogsCommandAndLengthWithoutChannelOrPayload() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val cid = byteArrayOf(0x21, 0x43, 0x65, 0x07)
        val cidHex = "21436507"
        val payload = byteArrayOf(0x53, 0x45, 0x43, 0x30, 0x36, 0x35)
        val payloadHex = "534543303635"
        Fido2Initializer.init(context)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L

        val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
        every { wrapper.connectionState } returns MutableStateFlow(HidConnectionState.Idle)
        every { wrapper.sessionSnapshot() } returns (0L to HidConnectionState.Idle)
        every { wrapper.sessionGeneration() } returns 0L
        val parser = HidReportParser()
        val transport = createTransport(wrapper, parser)

        try {
            val request = CtapHidMessage(cid.copyOf(), CTAPHID_CANCEL, payload.copyOf())
            val report = parser.encodeResponse(request).single()
            transport.processReport(report, 0L)

            val appended = readAppended(logFile, startingLength)
            val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
            val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
            assertTrue("process Logcat did not contain fixed CTAPHID command and payload-length metadata", logcat.contains("CTAPHID cmd=0x11 payloadLen=6"))
            assertFalse("channel identifier reached configured private output", appended.contains(cidHex))
            assertFalse("channel identifier reached process Logcat", logcat.contains(cidHex))
            assertFalse("payload bytes reached configured private output", appended.contains(payloadHex))
            assertFalse("payload bytes reached process Logcat", logcat.contains(payloadHex))
            Log.i("T122ProbeEvidence", "private-writer: ${appended.lineSequence().filter { it.contains("CTAPHID cmd=") }.joinToString(" | ")}")
            Log.i("T122ProbeEvidence", "product-logcat: ${logcat.lineSequence().filter { it.contains("CTAPHID cmd=") }.joinToString(" | ")}")
            report.fill(0)
            cid.fill(0)
            payload.fill(0)
            request.clearMemory()
        } finally {
            transport.disconnect()
            Logger.setLogWriters(emptyList())
        }
    }

    private fun createTransport(
        wrapper: BluetoothHidDeviceWrapper,
        parser: HidReportParser,
    ) =
        BluetoothHidTransportImpl(
            hidWrapper = wrapper,
            hidReportParser = parser,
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
