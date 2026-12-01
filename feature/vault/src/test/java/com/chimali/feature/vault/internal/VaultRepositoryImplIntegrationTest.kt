package com.chimali.feature.vault.internal

import app.cash.sqldelight.driver.jdbc.sqlite.JdbcSqliteDriver
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.common.result.getOrThrow
import com.chimali.core.data.eventsourcing.EventStoreRepositoryImpl
import com.chimali.core.data.eventsourcing.SnapshotRepositoryImpl
import com.chimali.core.database.VaultDatabase
import com.chimali.core.database.VaultQueries
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.vault.VaultCommand
import com.chimali.core.domain.eventsourcing.vault.VaultState
import com.chimali.core.security.api.EncryptionManager
import com.chimali.core.security.api.EventStoreKeyProvider
import com.chimali.feature.vault.api.VaultItem
import com.chimali.feature.vault.api.VaultType
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.util.UUID
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.test.runTest
import kotlinx.datetime.Instant
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test

class VaultRepositoryImplIntegrationTest {
    private lateinit var repository: VaultRepositoryImpl
    private lateinit var database: VaultDatabase
    private lateinit var driver: JdbcSqliteDriver
    private lateinit var aggregateService: CapturingAggregateService
    private val encryption = mockk<EncryptionManager>()
    private val keys = mockk<EventStoreKeyProvider>()

    @Before
    fun setUp() {
        driver = JdbcSqliteDriver(JdbcSqliteDriver.IN_MEMORY)
        VaultDatabase.Schema.create(driver)
        database = VaultDatabase(driver)
        coEvery { keys.getEventStoreKey(any()) } returns ByteArray(32) { 4 }
        every { encryption.encrypt(any(), any()) } answers { firstArg<ByteArray>().copyOf() }
        every { encryption.decrypt(any(), any()) } answers { firstArg<ByteArray>().copyOf() }
        val events = EventStoreRepositoryImpl(database, encryption, keys)
        val snapshots = SnapshotRepositoryImpl(database, encryption, keys)
        aggregateService =
            CapturingAggregateService(
                com.chimali.core.data.eventsourcing
                    .VaultAggregateServiceImpl(events, snapshots),
            )
        repository =
            VaultRepositoryImpl(
                database,
                aggregateService,
            )
    }

    @Test
    fun createUpdateReadAndDeleteProjectsAllVaultTypes() =
        runTest {
            val identityId = UUID.randomUUID()
            val items = VaultType.entries.map { type -> item(type, identityId) }

            items.forEach { repository.saveItem(it).getOrThrow() }
            val created = repository.getItems(null).getOrThrow()
            assertEquals(items.map { it.type }.toSet(), created.map { it.type }.toSet())

            val updated = items.first().copy(title = "Updated 🔐".toCharArray(), payload = byteArrayOf(8, 9))
            repository.saveItem(updated).getOrThrow()
            val reloaded = repository.getItems(null).getOrThrow().first { it.id == updated.id }
            assertArrayEquals("Updated 🔐".toCharArray(), reloaded.title)
            assertTrue(reloaded.payload.contentEquals(byteArrayOf(8, 9)))

            repository.deleteItem(updated.id).getOrThrow()
            val deletedState = requireNotNull(aggregateService.lastExecutedState)
            assertArrayEquals(CharArray(deletedState.title.size), deletedState.title)
            assertArrayEquals(ByteArray(deletedState.payload.size), deletedState.payload)
            assertTrue(repository.getItems(null).getOrThrow().none { it.id == updated.id })
        }

    @Test
    fun clearingReturnedItemOwnersDoesNotMutatePersistedVaultData() =
        runTest {
            val identityId = UUID.randomUUID()
            val source = item(VaultType.PASSWORD, identityId)
            val expectedTitle = source.title.copyOf()
            val expectedPayload = source.payload.copyOf()
            val expectedCrdt = source.crdtState.copyOf()
            try {
                repository.saveItem(source).getOrThrow()
                assertArrayEquals(CharArray(source.title.size), source.title)
                assertArrayEquals(ByteArray(source.payload.size), source.payload)
                assertArrayEquals(ByteArray(source.crdtState.size), source.crdtState)

                val firstRead = repository.getItems(null).getOrThrow().single()
                assertArrayEquals(expectedTitle, firstRead.title)
                assertArrayEquals(expectedPayload, firstRead.payload)
                assertArrayEquals(expectedCrdt, firstRead.crdtState)
                firstRead.clearMemory()

                val secondRead = repository.getItems(null).getOrThrow().single()
                try {
                    assertArrayEquals(expectedTitle, secondRead.title)
                    assertArrayEquals(expectedPayload, secondRead.payload)
                    assertArrayEquals(expectedCrdt, secondRead.crdtState)
                } finally {
                    secondRead.clearMemory()
                }
            } finally {
                source.clearMemory()
                expectedTitle.fill('\u0000')
                expectedPayload.fill(0)
                expectedCrdt.fill(0)
            }
        }

    @Test
    fun getItemsMapsJdbcSqlExceptionToDatabaseOutcome() =
        runTest {
            driver.close()

            val result = repository.getItems(null)

            assertEquals(
                DomainError.DatabaseError("Failed to load vault items"),
                (result as Outcome.Error).error,
            )
        }

    @Test
    fun deleteItemClearsReturnedAggregateStateWhenProjectionDeleteFails() =
        runTest {
            val id = UUID.randomUUID()
            val deletedState =
                VaultState(
                    id = id.toString(),
                    type = VaultType.PASSWORD.name,
                    title = "Synthetic deletion marker".toCharArray(),
                    payload = byteArrayOf(4, 5, 6),
                )
            val queries = mockk<VaultQueries>()
            val database = mockk<VaultDatabase>()
            val aggregate = mockk<AggregateService<VaultCommand, VaultState>>()
            every { database.vaultQueries } returns queries
            every { queries.delete_vault_entry(id.toString()) } throws IllegalStateException("synthetic failure")
            coEvery { aggregate.execute(id.toString(), any()) } returns Result.success(deletedState)

            val result = VaultRepositoryImpl(database, aggregate).deleteItem(id)

            assertEquals(
                DomainError.StorageError("Invalid state during delete"),
                (result as Outcome.Error).error,
            )
            assertArrayEquals(CharArray(deletedState.title.size), deletedState.title)
            assertArrayEquals(ByteArray(deletedState.payload.size), deletedState.payload)
        }

    @Test
    fun deleteItemClearsReturnedAggregateStateWhenProjectionDeleteThrowsSqlException() =
        runTest {
            val id = UUID.randomUUID()
            val deletedState =
                VaultState(
                    id = id.toString(),
                    type = VaultType.PASSWORD.name,
                    title = "Synthetic SQL deletion marker".toCharArray(),
                    payload = byteArrayOf(7, 8, 9),
                )
            val queries = mockk<VaultQueries>()
            val database = mockk<VaultDatabase>()
            val aggregate = mockk<AggregateService<VaultCommand, VaultState>>()
            every { database.vaultQueries } returns queries
            every { queries.delete_vault_entry(id.toString()) } throws
                android.database.SQLException("synthetic SQL failure")
            coEvery { aggregate.execute(id.toString(), any()) } returns Result.success(deletedState)

            val result = VaultRepositoryImpl(database, aggregate).deleteItem(id)

            assertEquals(
                DomainError.DatabaseError("Database error during delete"),
                (result as Outcome.Error).error,
            )
            assertArrayEquals(CharArray(deletedState.title.size), deletedState.title)
            assertArrayEquals(ByteArray(deletedState.payload.size), deletedState.payload)
        }

    @Test
    fun deleteItemMapsJdbcSqlExceptionAndClearsReturnedAggregateState() =
        runTest {
            val id = UUID.randomUUID()
            val deletedState =
                VaultState(
                    id = id.toString(),
                    type = VaultType.PASSWORD.name,
                    title = "Synthetic JDBC deletion marker".toCharArray(),
                    payload = byteArrayOf(17, 18, 19),
                )
            val queries = mockk<VaultQueries>()
            val database = mockk<VaultDatabase>()
            val aggregate = mockk<AggregateService<VaultCommand, VaultState>>()
            every { database.vaultQueries } returns queries
            every { queries.delete_vault_entry(id.toString()) } throws
                java.sql.SQLException("synthetic JDBC SQL failure")
            coEvery { aggregate.execute(id.toString(), any()) } returns Result.success(deletedState)

            val result = VaultRepositoryImpl(database, aggregate).deleteItem(id)

            assertEquals(
                DomainError.DatabaseError("Database error during delete"),
                (result as Outcome.Error).error,
            )
            assertArrayEquals(CharArray(deletedState.title.size), deletedState.title)
            assertArrayEquals(ByteArray(deletedState.payload.size), deletedState.payload)
        }

    @Test
    fun deleteItemClearsReturnedAggregateStateAndPropagatesCancellation() =
        runTest {
            val id = UUID.randomUUID()
            val deletedState =
                VaultState(
                    id = id.toString(),
                    type = VaultType.PASSWORD.name,
                    title = "Synthetic cancelled deletion marker".toCharArray(),
                    payload = byteArrayOf(10, 11, 12),
                )
            val queries = mockk<VaultQueries>()
            val database = mockk<VaultDatabase>()
            val aggregate = mockk<AggregateService<VaultCommand, VaultState>>()
            every { database.vaultQueries } returns queries
            val cancellation = CancellationException("synthetic cancellation")
            every { queries.delete_vault_entry(id.toString()) } throws cancellation
            coEvery { aggregate.execute(id.toString(), any()) } returns Result.success(deletedState)

            try {
                val failure = runCatching { VaultRepositoryImpl(database, aggregate).deleteItem(id) }.exceptionOrNull()

                assertTrue(
                    "delete cancellation must propagate instead of becoming a storage outcome: $failure",
                    failure is CancellationException,
                )
                assertArrayEquals(CharArray(deletedState.title.size), deletedState.title)
                assertArrayEquals(ByteArray(deletedState.payload.size), deletedState.payload)
            } finally {
                deletedState.clearSensitiveMemory()
            }
        }

    @Test
    fun saveItemPropagatesAggregateCancellationAfterClearingCommandBuffers() =
        runTest {
            val source = item(VaultType.PASSWORD, UUID.randomUUID())
            val cancellation = CancellationException("synthetic aggregate cancellation")
            val aggregate = mockk<AggregateService<VaultCommand, VaultState>>()
            coEvery { aggregate.execute(any(), any()) } throws cancellation
            val cancellableRepository = VaultRepositoryImpl(database, aggregate)

            try {
                val failure = runCatching { cancellableRepository.saveItem(source) }.exceptionOrNull()

                assertTrue(
                    "save cancellation must propagate instead of becoming a storage outcome: $failure",
                    failure is CancellationException,
                )
                assertArrayEquals(CharArray(source.title.size), source.title)
                assertArrayEquals(ByteArray(source.payload.size), source.payload)
                assertArrayEquals(ByteArray(source.crdtState.size), source.crdtState)
            } finally {
                source.clearMemory()
            }
        }

    @Test
    fun saveItemClearsAllInputOwnersWhenCancelledBeforeCommandConstruction() =
        runTest {
            val source = item(VaultType.PASSWORD, UUID.randomUUID())
            val cancellation = CancellationException("synthetic lookup cancellation")
            val queries = mockk<VaultQueries>()
            val database = mockk<VaultDatabase>()
            val aggregate = mockk<AggregateService<VaultCommand, VaultState>>()
            every { database.vaultQueries } returns queries
            every { queries.get_vault_entry_by_id(source.id.toString()) } throws cancellation
            val cancellableRepository = VaultRepositoryImpl(database, aggregate)

            val failure = runCatching { cancellableRepository.saveItem(source) }.exceptionOrNull()

            assertTrue(
                "lookup cancellation must propagate before any aggregate command is created: $failure",
                failure is CancellationException,
            )
            assertArrayEquals(CharArray(source.title.size), source.title)
            assertArrayEquals(ByteArray(source.payload.size), source.payload)
            assertArrayEquals(ByteArray(source.crdtState.size), source.crdtState)
        }

    @Test
    fun saveItemClearsAllInputOwnersWhenStorageFailsBeforeCommandConstruction() =
        runTest {
            val source =
                item(VaultType.PASSWORD, UUID.randomUUID())
                    .copy(crdtState = byteArrayOf(21, 22, 23))
            val queries = mockk<VaultQueries>()
            val database = mockk<VaultDatabase>()
            val aggregate = mockk<AggregateService<VaultCommand, VaultState>>()
            every { database.vaultQueries } returns queries
            every { queries.get_vault_entry_by_id(source.id.toString()) } throws
                android.database.SQLException("synthetic lookup failure")

            val result = VaultRepositoryImpl(database, aggregate).saveItem(source)

            assertEquals(
                DomainError.DatabaseError("Database error during save"),
                (result as Outcome.Error).error,
            )
            assertArrayEquals(CharArray(source.title.size), source.title)
            assertArrayEquals(ByteArray(source.payload.size), source.payload)
            assertArrayEquals(ByteArray(source.crdtState.size), source.crdtState)
        }

    @Test
    fun saveItemClearsAllSensitiveOwnersWhenProjectionWriteFailsAfterAggregateExecution() =
        runTest {
            val source =
                item(VaultType.PASSWORD, UUID.randomUUID())
                    .copy(crdtState = byteArrayOf(31, 32, 33))
            val aggregateState =
                VaultState(
                    id = source.id.toString(),
                    type = source.type.name,
                    title = "Synthetic aggregate result".toCharArray(),
                    payload = byteArrayOf(41, 42, 43),
                    identityId = source.identityId.toString(),
                )
            var submittedCommand: VaultCommand? = null
            val aggregate = mockk<AggregateService<VaultCommand, VaultState>>()
            coEvery { aggregate.execute(source.id.toString(), any()) } answers {
                submittedCommand = secondArg()
                driver.close()
                Result.success(aggregateState)
            }

            val result = VaultRepositoryImpl(database, aggregate).saveItem(source)

            assertEquals(
                DomainError.DatabaseError("Database error during save"),
                (result as Outcome.Error).error,
            )
            assertArrayEquals(CharArray(source.title.size), source.title)
            assertArrayEquals(ByteArray(source.payload.size), source.payload)
            assertArrayEquals(ByteArray(source.crdtState.size), source.crdtState)
            assertArrayEquals(CharArray(aggregateState.title.size), aggregateState.title)
            assertArrayEquals(ByteArray(aggregateState.payload.size), aggregateState.payload)
            val createCommand = submittedCommand as VaultCommand.Create
            assertArrayEquals(CharArray(createCommand.title.size), createCommand.title)
            assertArrayEquals(ByteArray(createCommand.payload.size), createCommand.payload)
        }

    private fun item(
        type: VaultType,
        identityId: UUID,
    ) = VaultItem(
        id = UUID.randomUUID(),
        type = type,
        title = type.name,
        payload = byteArrayOf(1, 2, 3),
        crdtState = byteArrayOf(),
        dateCreated = "2026-09-08T00:00:00Z",
        dateModified = "2026-09-08T00:00:00Z",
        lastBackedUpAt = null,
        identityId = identityId,
    )

    private class CapturingAggregateService(
        private val delegate: AggregateService<VaultCommand, VaultState>,
    ) : AggregateService<VaultCommand, VaultState> {
        var lastExecutedState: VaultState? = null
            private set

        override suspend fun getState(
            aggregateId: String,
            asOf: Instant?,
        ): Result<VaultState> = delegate.getState(aggregateId, asOf)

        override suspend fun execute(
            aggregateId: String,
            command: VaultCommand,
        ): Result<VaultState> =
            delegate.execute(aggregateId, command).also { result ->
                lastExecutedState = result.getOrNull()
            }
    }
}
