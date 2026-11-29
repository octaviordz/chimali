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
import com.chimali.fido2.bluetooth.BROADCAST_CID
import com.chimali.fido2.bluetooth.CTAPHID_INIT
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
import java.io.FileInputStream
import java.util.concurrent.CopyOnWriteArrayList
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportInitRotationHandoffDiagnosticT122ProbeTest {
    @Test
    fun initDiagnosticAndResponseSurviveConfiguredWriterRotation() {
        runBlocking {
            val instrumentation = InstrumentationRegistry.getInstrumentation()
            val context = instrumentation.targetContext
            val nonce = byteArrayOf(0x53, 0x45, 0x43, 0x30, 0x36, 0x35, 0x7A, 0x7A)
            val nonceHex = "5345433036357A7A"
            Fido2Initializer.init(context)
            val current = context.filesDir.resolve("logs/fido2_crash_log.txt")
            val backup = context.filesDir.resolve("logs/fido2_crash_log.bak")
            val originalCurrent = if (current.exists()) current.readBytes() else null
            val originalBackup = if (backup.exists()) backup.readBytes() else null
            val sentReports = CopyOnWriteArrayList<ByteArray>()
            val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
            val connected = HidConnectionState.Connected(mockk(relaxed = true))
            every { wrapper.connectionState } returns MutableStateFlow(connected)
            every { wrapper.sessionSnapshot() } returns (1L to connected)
            every { wrapper.sessionGeneration() } returns 1L
            every { wrapper.sendReport(any<ByteArray>(), any<Long>()) } answers {
                sentReports += firstArg<ByteArray>().copyOf()
                true
            }
            val parser = HidReportParser()
            val transport = createTransport(wrapper, parser)
            val request = CtapHidMessage(BROADCAST_CID.copyOf(), CTAPHID_INIT, nonce.copyOf())
            val incomingReport = parser.encodeResponse(request).single()
            var decodedResponse: CtapHidMessage? = null

            try {
                current.parentFile?.mkdirs()
                backup.delete()
                current.writeBytes(ByteArray(5 * 1024 * 1024 + 1) { 0x52 })
                transport.processReport(incomingReport, sessionGeneration = 1L)
                withTimeout(10_000) {
                    while (sentReports.isEmpty() || !current.exists() || !current.readText().contains("CTAPHID_INIT: channel assigned")) {
                        delay(50)
                    }
                }
                assertEquals("one INIT response report reached the sender", 1, sentReports.size)
                assertTrue("configured writer rotated the oversized file", backup.exists())
                assertTrue("rotated backup contains the oversized fixture", backup.length() > 5L * 1024L * 1024L)
                assertEquals("backup begins with the fixture byte", 0x52, FileInputStream(backup).use { it.read() })
                val outgoingReport = sentReports.single()
                decodedResponse = HidReportParser().processReport(outgoingReport).getOrThrow()
                assertNotNull("captured sender report decodes", decodedResponse)
                val response = requireNotNull(decodedResponse)
                assertEquals(CTAPHID_INIT, response.command)
                assertTrue("wire response echoes the synthetic nonce", response.payload.copyOfRange(0, 8).contentEquals(nonce))
                val assignedCid = response.payload.copyOfRange(8, 12)
                assertFalse("assigned CID is not the broadcast CID", assignedCid.contentEquals(BROADCAST_CID))
                val assignedCidHex = assignedCid.joinToString("") { "%02X".format(it) }
                val currentText = current.readText()
                val backupPrefix = FileInputStream(backup).use { input ->
                    ByteArray(64).also { input.read(it) }.decodeToString()
                }
                assertTrue("INIT diagnostic is in the rotated-in current file", currentText.contains("CTAPHID_INIT: channel assigned"))
                assertFalse("nonce is absent from the new current file", currentText.contains(nonceHex))
                assertFalse("allocated CID is absent from the new current file", currentText.contains(assignedCidHex))
                assertFalse("nonce is absent from the rotated backup", backupPrefix.contains(nonceHex))
                assertFalse("allocated CID is absent from the rotated backup", backupPrefix.contains(assignedCidHex))
                val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
                val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
                assertTrue("fixed INIT diagnostic appears in process Logcat", logcat.contains("CTAPHID_INIT: channel assigned"))
                assertFalse("nonce is absent from process Logcat", logcat.contains(nonceHex))
                assertFalse("allocated CID is absent from process Logcat", logcat.contains(assignedCidHex))
                Log.i("T122ProbeEvidence", "INIT diagnostic survived configured private-log rotation; sender handoff passed; output remained redacted")
            } finally {
                try {
                    transport.disconnect()
                } finally {
                    incomingReport.fill(0)
                    nonce.fill(0)
                    request.clearMemory()
                    sentReports.forEach { it.fill(0) }
                    decodedResponse?.clearMemory()
                    Logger.setLogWriters(emptyList())
                    restore(current, originalCurrent)
                    restore(backup, originalBackup)
                }
            }
        }
    }

    private fun createTransport(wrapper: BluetoothHidDeviceWrapper, parser: HidReportParser) =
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

    private fun restore(file: File, content: ByteArray?) {
        if (content == null) {
            file.delete()
        } else {
            file.parentFile?.mkdirs()
            file.writeBytes(content)
        }
    }
}
