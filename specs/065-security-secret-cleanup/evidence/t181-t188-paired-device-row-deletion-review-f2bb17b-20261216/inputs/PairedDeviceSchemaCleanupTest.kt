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
                assertEquals("AA:BB:CC:00:00:02", remaining.single().mac_address)
                assertNull(queries.select_by_address("AA:BB:CC:00:00:01").executeAsOneOrNull())

                // The repository flow agrees with the raw query state.
                val flowRows = repository.getAllPairedDevices().first()
                assertEquals(listOf("AA:BB:CC:00:00:02"), flowRows.map { it.macAddress })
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
        alias = null,
        lastUsedAt = createdAt,
        createdAt = createdAt,
    )
}
