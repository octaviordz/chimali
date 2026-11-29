package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.time.TimeProvider
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.repository.DestructiveCredentialBatchReader
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class DestructiveCredentialBatchReaderConfiguredT122ProbeTest {
    @Test
    fun enumerationFailureUsesConfiguredLogcatWithoutExceptionDetails() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "synthetic-t122-destructive-read-exception-marker"
        val dao = mockk<PasskeyCredentialDao>()
        every { dao.getAllCredentials() } throws android.database.SQLException(marker)
        val reader = DestructiveCredentialBatchReader(
            dao = dao,
            publicKeyDecoder = mockk<PublicKeyDecoder>(),
            timeProvider = mockk<TimeProvider>(),
            metadataProtectionService = mockk<CredentialMetadataProtectionService>(),
            onCredentialHydrated = {},
        )
        try {
            val before = readLogcat(instrumentation)
            val result = runBlocking { reader.read() }
            assertTrue("Synthetic DAO failure should return sanitized error", result is Outcome.Error)
            val expected = "CredentialRepository: Failed to enumerate destructive credential batch"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("Enumeration failure diagnostic must reach process Logcat", lines.any { it.contains(expected) })
            assertFalse("Exception details must not reach process Logcat", lines.any { it.contains(marker) })
            assertFalse("Diagnostic must be new to this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}