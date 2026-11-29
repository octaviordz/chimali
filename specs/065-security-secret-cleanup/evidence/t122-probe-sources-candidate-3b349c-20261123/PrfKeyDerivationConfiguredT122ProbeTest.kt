package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.fido2.data.crypto.HmacSecretProcessor
import com.chimali.fido2.data.crypto.PrfKeyDerivation
import com.chimali.fido2.domain.model.PrfExtensionInput
import io.mockk.coEvery
import io.mockk.mockk
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class PrfKeyDerivationConfiguredT122ProbeTest {
    @Test
    fun successAndUnavailableDiagnosticsUseConfiguredLogcatWithoutCredentialId() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val credentialId = "synthetic-t122-prf-credential-marker"
        val salt1 = ByteArray(32) { 0x31 }
        val salt2 = ByteArray(32) { 0x52 }
        val hmac = mockk<HmacSecretProcessor>()
        coEvery { hmac.process(credentialId, any()) } returns ByteArray(32) { 0x41 } andThen null andThen ByteArray(32) { 0x42 } andThen null
        val service = PrfKeyDerivation(hmac)
        val expected = listOf(
            "PRF output derived",
            "PRF output unavailable; optional extension omitted",
            "PRF second output unavailable; omitting optional output",
        )
        try {
            val before = readLogcat(instrumentation)
            runBlocking {
                service.derive(salt1, credentialId)?.fill(0)
                service.deriveAll(PrfExtensionInput.single(salt1), credentialId)?.clear()
                service.deriveAll(PrfExtensionInput.dual(salt1, salt2), credentialId)?.clear()
            }
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (expected.any { message -> after.lineSequence().none { it.contains(" $pid ") && it.contains(message) } } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val processLines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            expected.forEach { message -> assertTrue("Missing configured Logcat diagnostic: $message", processLines.any { it.contains(message) }) }
            assertFalse("Credential identifier must not reach process Logcat", processLines.any { it.contains(credentialId) })
            expected.forEach { message -> assertFalse("Diagnostic must be new to this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(message) }) }
        } finally {
            salt1.fill(0)
            salt2.fill(0)
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}