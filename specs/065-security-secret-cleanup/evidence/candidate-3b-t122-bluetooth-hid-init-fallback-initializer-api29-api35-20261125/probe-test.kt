package com.chimali.fido2.data.transport

import android.app.NotificationManager
import android.content.Context
import android.content.ContextWrapper
import android.os.ParcelFileDescriptor
import android.os.Process
import android.util.Log
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import com.chimali.core.events.Fido2EventBus
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import com.chimali.fido2.bluetooth.BROADCAST_CID
import com.chimali.fido2.bluetooth.CTAPHID_INIT
import com.chimali.fido2.bluetooth.CtapHidMessage
import com.chimali.fido2.bluetooth.HidConnectionState
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.domain.coordinator.PairedDeviceEventCoordinator
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import com.chimali.fido2.domain.service.UserVerificationService
import io.mockk.every
import io.mockk.mockk
import java.io.ByteArrayOutputStream
import java.io.File
import java.io.PrintStream
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportInitFallbackDiagnosticT122ProbeTest {
    @Test
    fun initDiagnosticUsesFixedFallbackWhenConfiguredPrivateWriterCannotOpenFile() {
        runBlocking {
            val instrumentation = InstrumentationRegistry.getInstrumentation()
            val context = instrumentation.targetContext
            val nonce = byteArrayOf(0x53, 0x45, 0x43, 0x30, 0x36, 0x35, 0x7A, 0x7A)
            val nonceHex = "5345433036357A7A"
            val marker = "SEC065_T122_INIT_FALLBACK_PATH_MARKER_9C41"
            val isolatedRoot = context.cacheDir.resolve("t122-init-fallback-path-blocker")
            isolatedRoot.deleteRecursively()
            isolatedRoot.mkdirs()
            val blockingLogsPath = isolatedRoot.resolve("logs")
            blockingLogsPath.writeText(marker)
            val isolatedContext =
                object : ContextWrapper(context) {
                    override fun getFilesDir(): File = isolatedRoot

                    override fun getSystemService(name: String): Any? =
                        if (name == Context.NOTIFICATION_SERVICE) {
                            mockk<NotificationManager>(relaxed = true)
                        } else {
                            super.getSystemService(name)
                        }
                }
            val originalErr = System.err
            val capturedErr = ByteArrayOutputStream()
            val syntheticStream = PrintStream(capturedErr, true, Charsets.UTF_8.name())
            System.setErr(syntheticStream)
            var transport: BluetoothHidTransportImpl? = null
            val request = CtapHidMessage(BROADCAST_CID.copyOf(), CTAPHID_INIT, nonce.copyOf())
            val parser = HidReportParser()
            val report = parser.encodeResponse(request).single()

            try {
                Fido2Initializer.init(isolatedContext)
                val wrapper = mockk<BluetoothHidDeviceWrapper>(relaxed = true)
                val connected = HidConnectionState.Connected(mockk(relaxed = true))
                every { wrapper.connectionState } returns MutableStateFlow(connected)
                every { wrapper.sessionSnapshot() } returns (1L to connected)
                every { wrapper.sessionGeneration() } returns 1L
                transport = createTransport(wrapper, parser)
                transport.processReport(report, sessionGeneration = 1L)

                val fallback = capturedErr.toString(Charsets.UTF_8.name())
                val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
                val logcat = ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
                assertTrue(
                    "transport diagnostic write failure uses a fixed fallback",
                    fallback.contains("CrashReportingWriter: local log unavailable") ||
                        fallback.contains("CrashReportingWriter: write failed"),
                )
                assertFalse("fallback omits host nonce", fallback.contains(nonceHex))
                assertFalse("fallback omits path marker", fallback.contains(marker))
                assertFalse("fallback omits filesystem path", fallback.contains(isolatedRoot.absolutePath))
                assertFalse("fallback omits exception detail", fallback.contains("not a directory"))
                assertTrue("fixed INIT diagnostic remains in configured Logcat", logcat.contains("CTAPHID_INIT: channel assigned"))
                assertFalse("Logcat omits host nonce", logcat.contains(nonceHex))
                assertFalse("Logcat omits path marker", logcat.contains(marker))
                val verifiedFallback =
                    if (fallback.contains("CrashReportingWriter: local log unavailable")) {
                        "CrashReportingWriter: local log unavailable"
                    } else {
                        "CrashReportingWriter: write failed"
                    }
                Log.i(
                    "T122ProbeEvidence",
                    "Fido2Initializer installed writers; INIT diagnostic reached configured Logcat; assertion-verified fallback: $verifiedFallback; synthetic markers absent",
                )
            } finally {
                try {
                    transport?.disconnect()
                } finally {
                    report.fill(0)
                    nonce.fill(0)
                    request.clearMemory()
                    Logger.setLogWriters(emptyList())
                    System.setErr(originalErr)
                    syntheticStream.close()
                    isolatedRoot.deleteRecursively()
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
}
