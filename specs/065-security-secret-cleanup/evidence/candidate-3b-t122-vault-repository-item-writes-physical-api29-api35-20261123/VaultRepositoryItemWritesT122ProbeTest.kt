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
import com.chimali.feature.vault.api.VaultItem
import com.chimali.feature.vault.api.VaultType
import java.util.UUID
import kotlinx.coroutines.runBlocking
import kotlinx.datetime.Instant
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class VaultRepositoryItemWritesT122ProbeTest {
    @Test
    fun saveDatabaseFailureUsesFixedDiagnostic() = runProbe(
        "VaultRepositoryImpl: Database failure during save",
        "SEC065_T122_SAVE_SQL_MARKER_177A",
        aggregate { _, _ -> Result.failure(IllegalStateException("SEC065_T122_SAVE_SQL_EXCEPTION_3DD2")) },
    ) { repo, driver, item ->
        driver.execute(null, "DROP TABLE vault_entry", 0)
        repo.saveItem(item)
    }

    @Test
    fun saveStateFailureUsesFixedDiagnostic() = runProbe(
        "VaultRepositoryImpl: State failure during save",
        "SEC065_T122_SAVE_STATE_MARKER_0C29",
        aggregate { _, _ -> throw IllegalStateException("SEC065_T122_SAVE_STATE_EXCEPTION_67B1") },
    ) { repo, _, item -> repo.saveItem(item) }

    @Test
    fun deleteAggregateFailureUsesFixedDiagnostic() = runProbe(
        "VaultRepositoryImpl: Aggregate delete failed while deleting vault item",
        "SEC065_T122_DELETE_AGGREGATE_MARKER_86F2",
        aggregate { _, _ -> Result.failure(IllegalStateException("SEC065_T122_DELETE_AGGREGATE_EXCEPTION_C411")) },
    ) { repo, _, item -> repo.deleteItem(item.id) }

    @Test
    fun deleteDatabaseFailureUsesFixedDiagnostic() = runProbe(
        "VaultRepositoryImpl: Database failure during delete",
        "SEC065_T122_DELETE_SQL_MARKER_916D",
        aggregate { _, _ -> Result.success(VaultState()) },
    ) { repo, driver, item ->
        driver.execute(null, "DROP TABLE vault_entry", 0)
        repo.deleteItem(item.id)
    }

    @Test
    fun deleteStateFailureUsesFixedDiagnostic() = runProbe(
        "VaultRepositoryImpl: State failure during delete",
        "SEC065_T122_DELETE_STATE_MARKER_4F20",
        aggregate { _, _ -> throw IllegalStateException("SEC065_T122_DELETE_STATE_EXCEPTION_17A9") },
    ) { repo, _, item -> repo.deleteItem(item.id) }

    private fun aggregate(execute: suspend (String, VaultCommand) -> Result<VaultState>) =
        object : AggregateService<VaultCommand, VaultState> {
            override suspend fun getState(aggregateId: String, asOf: Instant?): Result<VaultState> = error("not used")
            override suspend fun execute(aggregateId: String, command: VaultCommand): Result<VaultState> = execute(aggregateId, command)
        }

    private fun runProbe(
        expected: String,
        marker: String,
        aggregate: AggregateService<VaultCommand, VaultState>,
        action: suspend (VaultRepositoryImpl, AndroidSqliteDriver, VaultItem) -> Any,
    ) {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        val driver = AndroidSqliteDriver(VaultDatabase.Schema, context, name = null)
        val repository = VaultRepositoryImpl(VaultDatabase(driver), aggregate)
        val item = VaultItem(
            id = UUID.fromString("12345678-1234-5678-9abc-123456789abc"),
            type = VaultType.PASSWORD,
            title = "SEC065_T122_ITEM_TITLE_MARKER_B830".toCharArray(),
            payload = "SEC065_T122_ITEM_PAYLOAD_MARKER_526B".encodeToByteArray(),
            crdtState = byteArrayOf(7, 8, 9),
            dateCreated = "2026-11-23T00:00:00Z",
            dateModified = "2026-11-23T00:00:00Z",
            lastBackedUpAt = null,
            identityId = UUID.fromString("aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"),
        )
        val pid = Process.myPid().toString()
        val before = readLogcat(instrumentation)
        try {
            val result = runBlocking { action(repository, driver, item) }
            assertTrue("write failure should return a sanitized error", result is com.chimali.core.common.result.Outcome.Error<*>)
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed item write diagnostic must reach configured Logcat", lines.any { it.contains(expected) })
            assertFalse("synthetic item and exception markers must not reach Logcat", lines.any { it.contains(marker) || it.contains("SEC065_T122_") })
            assertFalse("diagnostic must be newly emitted", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            item.clearMemory()
            driver.close()
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
