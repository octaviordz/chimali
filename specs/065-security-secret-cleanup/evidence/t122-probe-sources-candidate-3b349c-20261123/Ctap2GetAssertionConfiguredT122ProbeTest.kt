package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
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
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class Ctap2GetAssertionConfiguredT122ProbeTest {
    @Test
    fun noCredentialDiagnosticUsesConfiguredLogcatWithoutRpAssociation() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "synthetic-t122-private-rp"
        val codec = CborCodec()
        val rpBytes = "$marker.example.com".encodeToByteArray()
        val hashBytes = ByteArray(32) { 0x2A }
        val request = codec.encodeToFido2Format(mapOf("1" to String(rpBytes), "2" to hashBytes))
        val hid = mockk<HidReportParser>()
        every { hid.encodeResponse(any()) } answers { listOf(firstArg<com.chimali.fido2.bluetooth.CtapHidMessage>().payload.copyOf()) }
        val useCase = mockk<GetAssertionUseCase>()
        coEvery { useCase.findCandidateSummaries(any()) } returns emptyList()
        val lock = mockk<CeremonyLock>()
        every { lock.tryLock() } returns true
        every { lock.unlock() } returns Unit
        val handler = Ctap2GetAssertionHandler(codec, mockk<HmacSecretProcessor>(relaxed = true), mockk<PrfKeyDerivation>(relaxed = true), hid, Fido2UiEventBus(), useCase, lock)
        try {
            val before = readLogcat(instrumentation)
            runBlocking { handler.handle(byteArrayOf(1, 2, 3, 4), request) }
            val expected = "GetAssertion: no matching credentials found — returning NO_CREDENTIALS"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("No-credential diagnostic must reach process Logcat", lines.any { it.contains(expected) })
            assertFalse("Synthetic RP association must not reach process Logcat", lines.any { it.contains(marker) })
            assertFalse("No-credential diagnostic must be new to this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            request.fill(0)
            rpBytes.fill(0)
            hashBytes.fill(0)
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}