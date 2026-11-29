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
import com.chimali.core.domain.eventsourcing.vault.clearSensitiveMemory
import com.chimali.feature.vault.api.VaultItem
import com.chimali.feature.vault.api.VaultType
import java.util.UUID
import kotlinx.datetime.Instant
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class VaultRepositoryConfiguredT122ProbeTest {
    @Test
    fun aggregateFailureUsesFixedConfiguredLogcatDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)

        val exceptionMarker = "SEC065_T122_VAULT_EXCEPTION_MARKER_6BC1"
        val itemId = UUID.fromString("12345678-1234-5678-9abc-123456789abc")
        val driver = AndroidSqliteDriver(VaultDatabase.Schema, context, name = null)
        val database = VaultDatabase(driver)
        val aggregate =
            object : AggregateService<VaultCommand, VaultState> {
                override suspend fun getState(aggregateId: String, asOf: Instant?): Result<VaultState> =
                    Result.failure(IllegalStateException(exceptionMarker))

                override suspend fun execute(aggregateId: String, command: VaultCommand): Result<VaultState> =
                    Result.failure(IllegalStateException(exceptionMarker))
            }
        val repository = VaultRepositoryImpl(database, aggregate)
        val item =
            VaultItem(
                id = itemId,
                type = VaultType.PASSWORD,
                title = "SEC065_T122_VAULT_TITLE_MARKER_51F8".toCharArray(),
                payload = byteArrayOf(0x53, 0x45, 0x43, 0x30, 0x36, 0x35),
                crdtState = byteArrayOf(),
                dateCreated = "2026-11-23T00:00:00Z",
                dateModified = "2026-11-23T00:00:00Z",
                lastBackedUpAt = null,
                identityId = UUID.fromString("aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee"),
            )
        val before = readLogcat(instrumentation)
        try {
            val result = runBlocking { repository.saveItem(item) }
            assertTrue("synthetic aggregate failure should return an error", result is com.chimali.core.common.result.Outcome.Error)

            val expected = "VaultRepositoryImpl: Aggregate execution failed while saving vault item"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val processLines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed aggregate diagnostic must reach configured Logcat", processLines.any { it.contains(expected) })
            assertFalse("item ID, title or exception markers must not reach Logcat", processLines.any { it.contains(itemId.toString()) || it.contains("SEC065_T122_VAULT_TITLE_MARKER") || it.contains(exceptionMarker) })
            assertFalse("diagnostic must be newly emitted by this probe", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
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
