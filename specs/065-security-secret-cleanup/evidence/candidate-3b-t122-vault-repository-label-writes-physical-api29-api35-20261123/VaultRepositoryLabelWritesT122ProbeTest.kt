package com.chimali.feature.vault.internal

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import app.cash.sqldelight.driver.android.AndroidSqliteDriver
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.database.VaultDatabase
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.vault.VaultCommand
import com.chimali.core.domain.eventsourcing.vault.VaultState
import java.util.UUID
import kotlinx.coroutines.runBlocking
import kotlinx.datetime.Instant
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class VaultRepositoryLabelWritesT122ProbeTest {
    @Test
    fun setLabelsSqlFailureUsesFixedDiagnostic() = runProbe("VaultRepositoryImpl: Failed to set item labels", "SEC065_T122_LABEL_WRITE_SET_MARKER_6C19") { repo, driver ->
        driver.execute(null, "DROP TABLE vault_entry_label", 0)
        repo.setItemLabels(UUID.fromString("11111111-2222-3333-4444-555555555555"), listOf(UUID.fromString("aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee")))
    }

    @Test
    fun createLabelSqlFailureUsesFixedDiagnostic() = runProbe("VaultRepositoryImpl: Failed to create label", "SEC065_T122_LABEL_WRITE_CREATE_MARKER_2A08") { repo, driver ->
        driver.execute(null, "DROP TABLE label", 0)
        repo.createLabel("SEC065_T122_LABEL_WRITE_CREATE_MARKER_2A08", "#123456")
    }

    @Test
    fun deleteLabelSqlFailureUsesFixedDiagnostic() = runProbe("VaultRepositoryImpl: Failed to delete label", "SEC065_T122_LABEL_WRITE_DELETE_MARKER_99D0") { repo, driver ->
        driver.execute(null, "DROP TABLE label", 0)
        repo.deleteLabel(UUID.fromString("aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"))
    }

    private fun runProbe(expected: String, marker: String, action: suspend (VaultRepositoryImpl, AndroidSqliteDriver) -> Any) {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        val driver = AndroidSqliteDriver(VaultDatabase.Schema, context, name = null)
        val database = VaultDatabase(driver)
        val aggregate = object : AggregateService<VaultCommand, VaultState> {
            override suspend fun getState(aggregateId: String, asOf: Instant?): Result<VaultState> = error("not used")
            override suspend fun execute(aggregateId: String, command: VaultCommand): Result<VaultState> = error("not used")
        }
        val repository = VaultRepositoryImpl(database, aggregate)
        val pid = Process.myPid().toString()
        val before = readLogcat(instrumentation)
        try {
            val result = runBlocking { action(repository, driver) }
            assertTrue("database failure should return a sanitized error", result is com.chimali.core.common.result.Outcome.Error<*>)
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed label write diagnostic must reach configured Logcat", lines.any { it.contains(expected) })
            assertFalse("synthetic marker must not reach Logcat", lines.any { it.contains(marker) })
            assertFalse("diagnostic must be newly emitted", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            driver.close()
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
