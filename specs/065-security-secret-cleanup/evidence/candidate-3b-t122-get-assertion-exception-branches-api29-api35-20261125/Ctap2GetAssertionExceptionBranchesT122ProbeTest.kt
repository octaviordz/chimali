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
import com.chimali.fido2.domain.exception.Fido2Exception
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

class Ctap2GetAssertionExceptionBranchesT122ProbeTest {
    @Test
    fun exceptionDiagnosticsUseConfiguredLogcatAndOmitSyntheticDetails() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "synthetic-t122-get-assertion-exception-detail"
        val rpMarker = "synthetic-t122-get-assertion-rp.example"
        val rpBytes = rpMarker.encodeToByteArray()
        val request = CborCodec().encodeToFido2Format(mapOf("1" to String(rpBytes), "2" to ByteArray(32) { 0x5A }))
        val cases = listOf(
            Case(Fido2Exception.InvalidFormatException(marker), 0x12, "GetAssertion failed with a FIDO2 error"),
            Case(Fido2Exception.InvalidParameter(marker), 0x12, "GetAssertion rejected an invalid parameter"),
            Case(Fido2Exception.UserVerificationException(marker), 0x17, "GetAssertion failed with a FIDO2 error"),
            Case(IOException(marker), 0x7F, "GetAssertion failed with an I/O error"),
            Case(IllegalArgumentException(marker), 0x7F, "GetAssertion rejected an invalid argument"),
            Case(IllegalStateException(marker), 0x7F, "GetAssertion encountered an invalid state"),
        )
        try {
            for ((index, case) in cases.withIndex()) {
                val codec = CborCodec()
                val useCase = mockk<GetAssertionUseCase>()
                coEvery { useCase.findCandidateSummaries(any()) } throws case.failure
                val lock = mockk<CeremonyLock>()
                every { lock.tryLock() } returns true
                every { lock.unlock() } returns Unit
                val handler = Ctap2GetAssertionHandler(
                    codec,
                    mockk<HmacSecretProcessor>(relaxed = true),
                    mockk<PrfKeyDerivation>(relaxed = true),
                    mockk<HidReportParser>(),
                    Fido2UiEventBus(),
                    useCase,
                    lock,
                )
                val before = readLogcat(instrumentation)
                val pid = Process.myPid().toString()
                val priorMessageCount = before.lineSequence().count { it.contains(" $pid ") && it.contains(case.expectedMessage) }
                val result = runBlocking { handler.handleRaw(request) }
                assertArrayEquals("Unexpected CTAP status for ${case.failure::class.simpleName}", byteArrayOf(case.status.toByte()), result.responseBytes)
                val deadline = SystemClock.elapsedRealtime() + 5_000L
                var after = readLogcat(instrumentation)
                while (after.lineSequence().count { it.contains(" $pid ") && it.contains(case.expectedMessage) } <= priorMessageCount && SystemClock.elapsedRealtime() < deadline) {
                    SystemClock.sleep(50L)
                    after = readLogcat(instrumentation)
                }
                val currentLines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
                val currentMessageCount = currentLines.count { it.contains(case.expectedMessage) }
                assertTrue("Missing configured Logcat output for ${case.failure::class.simpleName}", currentMessageCount > priorMessageCount)
                assertFalse("Synthetic exception or RP detail reached process Logcat for case $index", currentLines.any { it.contains(marker) || it.contains(rpMarker) })
            }
        } finally {
            request.fill(0)
            rpBytes.fill(0)
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private data class Case(val failure: Exception, val status: Int, val expectedMessage: String)

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}




