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
import com.chimali.fido2.domain.exception.Fido2Exception
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import com.chimali.fido2.domain.service.UserVerificationService
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.io.File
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
class BluetoothHidTransportConnectDevicePermissionT122ProbeTest {
    @Test
    fun startupPermissionFailureLogsFixedHostAndTransportDiagnostics() {
        runBlocking {
            val instrumentation = InstrumentationRegistry.getInstrumentation()
            val context = instrumentation.targetContext
            val marker = "SEC065_T122_HOST_CONNECT_CAUSE_MARKER_20261124"
            Fido2Initializer.init(context)
            val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
            val startingLength = if (logFile.exists()) logFile.length() else 0L

            val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
            every { wrapper.sessionSnapshot() } returns (0L to HidConnectionState.Idle)
            every { wrapper.connectionState } returns MutableStateFlow(HidConnectionState.Idle)
            coEvery { wrapper.initialize() } returns
                Result.failure(
                    Fido2Exception.BluetoothPermissionDenied(
                        "Bluetooth permission denied",
                        SecurityException(marker),
                    ),
                )
            val transport = createTransport(wrapper)

            try {
                val result = transport.connectDevice("AA:BB:CC:DD:EE:FF")
                assertTrue("host connection should fail", result.isFailure)
                val failure = result.exceptionOrNull() as Fido2Exception.BluetoothPermissionDenied
                assertEquals("Bluetooth permission denied", failure.message)
                assertEquals(marker, failure.cause?.message)

                val deadline = System.nanoTime() + TimeUnit.SECONDS.toNanos(10)
                var appended = readAppended(logFile, startingLength)
                while ((!appended.contains("Bluetooth HID transport connection failed") || !appended.contains("Bluetooth HID host connection failed")) && System.nanoTime() < deadline) {
                    Thread.sleep(50)
                    appended = readAppended(logFile, startingLength)
                }
                assertTrue("fixed transport diagnostic was absent from configured private output", appended.contains("Bluetooth HID transport connection failed"))
                assertTrue("fixed host diagnostic was absent from configured private output", appended.contains("Bluetooth HID host connection failed"))
                assertFalse("synthetic cause reached configured private output", appended.contains(marker))

                val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
                val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
                assertTrue("fixed transport diagnostic was absent from process Logcat", logcat.contains("Bluetooth HID transport connection failed"))
                assertTrue("fixed host diagnostic was absent from process Logcat", logcat.contains("Bluetooth HID host connection failed"))
                assertFalse("synthetic cause reached process Logcat", logcat.contains(marker))
                assertFalse("synthetic cause text reached process Logcat", logcat.contains("SecurityException: $marker"))

                val privateExcerpt = appended.lineSequence().filter { it.contains("Bluetooth HID transport connection failed") || it.contains("Bluetooth HID host connection failed") }.joinToString("\n")
                Log.i("T122ProbeEvidence", "private-writer: $privateExcerpt")
                val logcatExcerpt = logcat.lineSequence().filter { it.contains("Bluetooth HID transport connection failed") || it.contains("Bluetooth HID host connection failed") }.joinToString("\n")
                Log.i("T122ProbeEvidence", "product-logcat: $logcatExcerpt")
            } finally {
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

    private fun readAppended(file: File, originalLength: Long): String {
        if (!file.exists()) return ""
        return RandomAccessFile(file, "r").use { handle ->
            val offset = if (handle.length() < originalLength) 0L else originalLength
            handle.seek(offset)
            ByteArray((handle.length() - offset).toInt()).also(handle::readFully).decodeToString()
        }
    }
}
