package com.chimali.fido2

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.security.api.MetadataLookupKeyUnavailableException
import com.chimali.fido2.data.crypto.PublicKeyDecoder
import com.chimali.fido2.data.dao.PasskeyCredentialDao
import com.chimali.fido2.data.repository.DestructiveCredentialBatchReader
import com.chimali.fido2.data.service.CredentialMetadataProtectionService
import io.mockk.every
import io.mockk.mockk
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.sql.SQLException

class DestructiveCredentialBatchReaderAdditionalBranchesT122ProbeTest {
    @Test
    fun jdbcAndLookupKeyFailuresUseFixedConfiguredDiagnostics() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        Fido2Initializer.init(instrumentation.targetContext)
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "synthetic-t122-jdbc-enumeration-detail"
        val dao = mockk<PasskeyCredentialDao>()
        every { dao.getAllCredentials() } returns flow { throw SQLException(marker) } andThen flow { throw MetadataLookupKeyUnavailableException() }
        val reader = DestructiveCredentialBatchReader(
            dao = dao,
            publicKeyDecoder = mockk<PublicKeyDecoder>(),
            timeProvider = mockk<TimeProvider>(),
            metadataProtectionService = mockk<CredentialMetadataProtectionService>(),
            onCredentialHydrated = {},
        )
        val expected = listOf(
            "CredentialRepository: Failed to enumerate destructive credential batch",
            "CredentialRepository: Destructive credential lookup key unavailable",
        )
        try {
            val before = readLogcat(instrumentation)
            runBlocking {
                assertTrue(reader.read() is Outcome.Error)
                assertTrue(reader.read() is Outcome.Error)
            }
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (expected.any { message -> after.lineSequence().none { it.contains(" $pid ") && it.contains(message) } } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            expected.forEach { message -> assertTrue("Missing configured Logcat diagnostic: $message", lines.any { it.contains(message) }) }
            assertFalse("Synthetic JDBC detail must not reach process Logcat", lines.any { it.contains(marker) })
            expected.forEach { message -> assertFalse("Diagnostic must be new to this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(message) }) }
        } finally {
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}