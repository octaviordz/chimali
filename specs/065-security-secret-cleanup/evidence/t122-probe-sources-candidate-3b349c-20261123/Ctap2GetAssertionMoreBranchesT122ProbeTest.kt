package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.bluetooth.CtapHidMessage
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.data.crypto.HmacSecretProcessor
import com.chimali.fido2.data.crypto.PrfKeyDerivation
import com.chimali.fido2.domain.service.CeremonyLock
import com.chimali.fido2.domain.usecase.GetAssertionUseCase
import com.chimali.fido2.presentation.navigation.Fido2UiEventBus
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.IOException

class Ctap2GetAssertionMoreBranchesT122ProbeTest {
    @Test
    fun busyAndIoFailureDiagnosticsUseConfiguredLogcatWithoutDetails() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "synthetic-t122-get-assertion-io-detail"
        val codec = CborCodec()
        val rpBytes = "synthetic-t122-rp.example".encodeToByteArray()
        val request = codec.encodeToFido2Format(mapOf("1" to String(rpBytes), "2" to ByteArray(32) { 0x5A }))
        val hid = mockk<HidReportParser>()
        every { hid.encodeResponse(any()) } answers { listOf(firstArg<CtapHidMessage>().payload.copyOf()) }
        val useCase = mockk<GetAssertionUseCase>()
        coEvery { useCase.findCandidateSummaries(any()) } throws IOException(marker)
        val lock = mockk<CeremonyLock>()
        every { lock.tryLock() } returns false andThen true
        every { lock.unlock() } returns Unit
        val handler = Ctap2GetAssertionHandler(codec, mockk<HmacSecretProcessor>(relaxed = true), mockk<PrfKeyDerivation>(relaxed = true), hid, Fido2UiEventBus(), useCase, lock)
        val expected = listOf(
            "GetAssertion: Authenticator is busy with another ceremony — returning CHANNEL_BUSY",
            "GetAssertion failed with an I/O error",
        )
        try {
            val before = readLogcat(instrumentation)
            runBlocking {
                assertArrayEquals(byteArrayOf(0x06), handler.handle(byteArrayOf(1, 2, 3, 4), byteArrayOf(1)).single())
                assertArrayEquals(byteArrayOf(0x7F), handler.handle(byteArrayOf(1, 2, 3, 4), request).single())
            }
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (expected.any { message -> after.lineSequence().none { it.contains(" $pid ") && it.contains(message) } } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            expected.forEach { message -> assertTrue("Missing configured Logcat message: $message", lines.any { it.contains(message) }) }
            assertFalse("Synthetic exception/RP markers must not reach process Logcat", lines.any { it.contains(marker) || it.contains("synthetic-t122-rp") })
            expected.forEach { message -> assertFalse("Diagnostic must be new to this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(message) }) }
        } finally {
            request.fill(0)
            rpBytes.fill(0)
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}