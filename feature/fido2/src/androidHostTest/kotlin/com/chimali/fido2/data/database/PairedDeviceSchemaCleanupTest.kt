package com.chimali.fido2.data.database

import app.cash.sqldelight.driver.jdbc.sqlite.JdbcSqliteDriver
import com.chimali.core.common.result.Outcome
import com.chimali.fido2.data.repository.PairedDeviceRepositoryImpl
import com.chimali.fido2.domain.model.PairedDevice
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertIs
import kotlin.test.assertNull
import kotlinx.coroutines.flow.first
import kotlinx.coroutines.test.runTest

/** Proves the paired_device schema cleanup path removes exactly the targeted row. */
class PairedDeviceSchemaCleanupTest {
    @Test
    fun `deleteDevice removes only the targeted paired device row`() =
        runTest {
            val driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
            try {
                Fido2Database.Schema.create(driver)
                val database = Fido2Database(driver)
                val repository = PairedDeviceRepositoryImpl(database)
                val queries = database.pairedDeviceQueries

                repository.saveDevice(device("AA:BB:CC:00:00:01", createdAt = 1_000L))
                repository.saveDevice(device("AA:BB:CC:00:00:02", createdAt = 2_000L))
                assertEquals(2, queries.select_all().executeAsList().size)

                val deleteResult = repository.deleteDevice("AA:BB:CC:00:00:01")
                assertIs<Outcome.Success<*>>(deleteResult)

                val remaining = queries.select_all().executeAsList()
                assertEquals(1, remaining.size)
                val retainedRow = remaining.single()
                assertEquals("AA:BB:CC:00:00:02", retainedRow.mac_address)
                assertEquals("synthetic-host-AA:BB:CC:00:00:02", retainedRow.name)
                assertEquals("synthetic-alias-AA:BB:CC:00:00:02", retainedRow.alias)
                assertEquals(0x0200L, retainedRow.device_class)
                assertEquals(2_000L, retainedRow.created_at)
                assertEquals(2_000L, retainedRow.last_used_at)
                assertNull(queries.select_by_address("AA:BB:CC:00:00:01").executeAsOneOrNull())

                // The repository flow agrees with the raw query state and preserves
                // the complete owner for the paired identity that remains.
                val flowRows = repository.getAllPairedDevices().first()
                assertEquals(listOf(device("AA:BB:CC:00:00:02", createdAt = 2_000L)), flowRows)
            } finally {
                driver.close()
            }
        }

    private fun device(
        mac: String,
        createdAt: Long,
    ) = PairedDevice(
        macAddress = mac,
        name = "synthetic-host-$mac",
        deviceClass = 0x0200,
        alias = "synthetic-alias-$mac",
        lastUsedAt = createdAt,
        createdAt = createdAt,
    )
}
