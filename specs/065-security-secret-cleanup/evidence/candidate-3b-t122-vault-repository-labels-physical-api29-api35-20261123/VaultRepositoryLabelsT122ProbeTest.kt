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
import kotlinx.coroutines.runBlocking
import kotlinx.datetime.Instant
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class VaultRepositoryLabelsT122ProbeTest {
    @Test
    fun invalidLabelUuidUsesFixedConfiguredLogcatDiagnostic() {
        runProbe("VaultRepositoryImpl: Invalid label data", "SEC065_T122_LABEL_UUID_MARKER_3B71") { database, _ ->
            database.vaultQueries.insert_label("SEC065_T122_LABEL_UUID_MARKER_3B71", "#123456", "SEC065_T122_LABEL_NAME_MARKER_938D").value
        }
    }

    @Test
    fun labelSqlFailureUsesFixedConfiguredLogcatDiagnostic() {
        runProbe("VaultRepositoryImpl: Failed to get labels", "SEC065_T122_LABEL_SQL_MARKER_A241") { _, driver ->
            driver.execute(null, "DROP TABLE label", 0)
        }
    }

    private fun runProbe(expected: String, marker: String, arrangeAndQuery: (VaultDatabase, AndroidSqliteDriver) -> Unit) {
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
            val result = runBlocking {
                arrangeAndQuery(database, driver)
                repository.getLabels()
            }
            assertTrue("label failure should return a sanitized error", result is com.chimali.core.common.result.Outcome.Error)
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed label diagnostic must reach configured Logcat", lines.any { it.contains(expected) })
            assertFalse("synthetic marker must not reach Logcat", lines.any { it.contains(marker) || it.contains("SEC065_T122_LABEL_NAME_MARKER") })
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
