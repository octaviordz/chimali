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
import org.junit.Assert.assertTrue
import org.junit.Test

class VaultRepositorySqlFailureT122ProbeTest {
    @Test
    fun missingTableUsesFixedConfiguredLogcatDiagnostic() {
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
        val expected = "VaultRepositoryImpl: Failed to load vault items"
        val before = readLogcat(instrumentation)
        try {
            driver.execute(null, "DROP TABLE vault_entry", 0)
            val result = runBlocking { repository.getItems(labelId = null) }
            assertTrue("closed SQLDelight driver should return sanitized error", result is com.chimali.core.common.result.Outcome.Error)
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed SQL failure diagnostic must reach configured Logcat", lines.any { it.contains(expected) })
            assertTrue("diagnostic must be newly emitted", before.lineSequence().none { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            runCatching { driver.close() }
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}



