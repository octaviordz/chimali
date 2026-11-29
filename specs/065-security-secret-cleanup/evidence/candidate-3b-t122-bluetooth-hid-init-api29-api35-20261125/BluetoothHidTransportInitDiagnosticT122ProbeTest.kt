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
import com.chimali.fido2.bluetooth.CTAPHID_INIT
import com.chimali.fido2.bluetooth.BROADCAST_CID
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
class BluetoothHidTransportInitDiagnosticT122ProbeTest {
    @Test
    fun initChannelAssignmentDiagnosticOmitsBroadcastChannelAndNonce() {
        runBlocking {
            val instrumentation = InstrumentationRegistry.getInstrumentation()
            val context = instrumentation.targetContext
            val nonce = byteArrayOf(0x53, 0x45, 0x43, 0x30, 0x36, 0x35, 0x7A, 0x7A)
            val nonceHex = "5345433036357A7A"
            val broadcastCidHex = "FFFFFFFF"
            Fido2Initializer.init(context)
            val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
            val startingLength = if (logFile.exists()) logFile.length() else 0L

            val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
            val connected = HidConnectionState.Connected(mockk(relaxed = true))
            every { wrapper.connectionState } returns MutableStateFlow(connected)
            every { wrapper.sessionSnapshot() } returns (1L to connected)
            every { wrapper.sessionGeneration() } returns 1L
            val parser = HidReportParser()
            val transport = createTransport(wrapper, parser)
            val request = CtapHidMessage(BROADCAST_CID.copyOf(), CTAPHID_INIT, nonce.copyOf())
            val report = parser.encodeResponse(request).single()

            try {
                transport.processReport(report, sessionGeneration = 1L)

                val privateOutput = readAppended(logFile, startingLength)
                val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
                val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
                assertTrue("fixed channel-assignment diagnostic was absent from configured private output", privateOutput.contains("CTAPHID_INIT: channel assigned"))
                assertTrue("fixed channel-assignment diagnostic was absent from process Logcat", logcat.contains("CTAPHID_INIT: channel assigned"))
                assertFalse("broadcast channel identifier reached configured private output", privateOutput.contains(broadcastCidHex))
                assertFalse("broadcast channel identifier reached process Logcat", logcat.contains(broadcastCidHex))
                assertFalse("host nonce reached configured private output", privateOutput.contains(nonceHex))
                assertFalse("host nonce reached process Logcat", logcat.contains(nonceHex))
                Log.i("T122ProbeEvidence", "private-writer: ${privateOutput.lineSequence().filter { it.contains("CTAPHID_INIT:") }.joinToString(" | ")}")
                Log.i("T122ProbeEvidence", "product-logcat: ${logcat.lineSequence().filter { it.contains("CTAPHID_INIT:") }.joinToString(" | ")}")
            } finally {
                transport.disconnect()
                report.fill(0)
                nonce.fill(0)
                request.clearMemory()
                Logger.setLogWriters(emptyList())
            }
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
