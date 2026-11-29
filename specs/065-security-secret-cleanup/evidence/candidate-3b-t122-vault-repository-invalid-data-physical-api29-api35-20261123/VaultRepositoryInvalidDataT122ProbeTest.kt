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

class VaultRepositoryInvalidDataT122ProbeTest {
    @Test
    fun invalidTypeUsesFixedConfiguredLogcatDiagnostic() {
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
        val typeMarker = "SEC065_T122_INVALID_TYPE_MARKER_78A1"
        val titleMarker = "SEC065_T122_INVALID_TITLE_MARKER_45D2"
        val id = "12345678-1234-5678-9abc-123456789abc"
        val pid = Process.myPid().toString()
        val expected = "VaultRepositoryImpl: Invalid data in vault entries"
        val before = readLogcat(instrumentation)
        try {
            database.vaultQueries.insert_vault_entry(
                id = id,
                date_created = "2026-11-23T00:00:00Z",
                date_modified = "2026-11-23T00:00:00Z",
                last_backed_up_at = null,
                crdt_state = byteArrayOf(1, 2, 3),
                doc_id = "SEC065_T122_DOC_MARKER_0B31",
                encrypted_payload = byteArrayOf(4, 5, 6),
                identity_id = "aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee",
                title = titleMarker.encodeToByteArray(),
                type = typeMarker,
            ).value
            val result = runBlocking { repository.getItems(labelId = null) }
            assertTrue("invalid row should return a sanitized error", result is com.chimali.core.common.result.Outcome.Error)
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed invalid-data diagnostic must reach configured Logcat", lines.any { it.contains(expected) })
            assertFalse("synthetic row markers must not reach Logcat", lines.any { it.contains(typeMarker) || it.contains(titleMarker) || it.contains("SEC065_T122_DOC_MARKER") })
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
