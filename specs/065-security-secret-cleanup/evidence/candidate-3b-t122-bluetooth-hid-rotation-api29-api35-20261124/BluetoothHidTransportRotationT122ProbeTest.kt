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
import java.io.FileInputStream
import java.io.RandomAccessFile
import java.util.concurrent.TimeUnit
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportRotationT122ProbeTest {
    @Test
    fun candidateParserFailureReachesCurrentFileAfterConfiguredRotation() {
        runBlocking {
            val instrumentation = InstrumentationRegistry.getInstrumentation()
            val context = instrumentation.targetContext
            Fido2Initializer.init(context)
            val current = context.filesDir.resolve("logs/fido2_crash_log.txt")
            val backup = context.filesDir.resolve("logs/fido2_crash_log.bak")
            val originalCurrent = if (current.exists()) current.readBytes() else null
            val originalBackup = if (backup.exists()) backup.readBytes() else null
            val markerBytes = byteArrayOf(0x53, 0x45, 0x43, 0x30, 0x36, 0x35)
            val malformedReport = ByteArray(61) { index -> if (index in 17..22) markerBytes[index - 17] else 0x52 }
            val transport = createTransport()
            try {
                current.parentFile?.mkdirs()
                backup.delete()
                current.writeBytes(ByteArray(5 * 1024 * 1024 + 1) { 0x52 })
                transport.processReport(malformedReport, 0L)

                val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
                while ((!current.exists() || !current.readText().contains("Bluetooth HID report parsing failed")) && System.nanoTime() < deadline) {
                    kotlinx.coroutines.delay(50)
                }
                assertTrue("configured writer did not create the rotated backup", backup.exists())
                assertTrue("configured writer did not rotate the oversized current file", backup.length() > 5L * 1024L * 1024L)
                assertEquals("rotation fixture prefix changed", 0x52, FileInputStream(backup).use { it.read() })
                val currentText = current.readText()
                assertTrue("transport parser diagnostic missing from new current file", currentText.contains("Bluetooth HID report parsing failed"))
                assertFalse("synthetic marker leaked into rotated current output", currentText.contains("534543303635"))
                assertFalse("synthetic marker leaked into rotated backup output", FileInputStream(backup).use { input ->
                    val prefix = ByteArray(32)
                    input.read(prefix)
                    prefix.decodeToString().contains("534543303635")
                })

                val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
                val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
                assertTrue("transport parser diagnostic missing from process Logcat", logcat.contains("Bluetooth HID report parsing failed"))
                assertFalse("synthetic marker leaked into process Logcat", logcat.contains("534543303635"))
                Log.i("T122ProbeEvidence", "rotated-current: ${currentText.lineSequence().filter { it.contains("Bluetooth HID report parsing failed") }.joinToString(" | ")}")
                Log.i("T122ProbeEvidence", "product-logcat: ${logcat.lineSequence().filter { it.contains("Bluetooth HID report parsing failed") }.joinToString(" | ")}")
            } finally {
                transport.disconnect()
                malformedReport.fill(0)
                markerBytes.fill(0)
                Logger.setLogWriters(emptyList())
                restore(current, originalCurrent)
                restore(backup, originalBackup)
            }
        }
    }

    private fun createTransport(): BluetoothHidTransportImpl {
        val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
        every { wrapper.connectionState } returns MutableStateFlow(HidConnectionState.Idle)
        every { wrapper.sessionSnapshot() } returns (0L to HidConnectionState.Idle)
        every { wrapper.sessionGeneration() } returns 0L
        return BluetoothHidTransportImpl(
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
    }

    private fun restore(file: File, content: ByteArray?) {
        if (content == null) {
            file.delete()
        } else {
            file.parentFile?.mkdirs()
            file.writeBytes(content)
        }
    }
}
