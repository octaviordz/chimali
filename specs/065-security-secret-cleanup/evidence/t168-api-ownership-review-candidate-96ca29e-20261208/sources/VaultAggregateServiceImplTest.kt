package com.chimali.core.data.eventsourcing

import com.chimali.core.common.annotation.Req
import com.chimali.core.domain.eventsourcing.AggregateService
import com.chimali.core.domain.eventsourcing.DomainEvent
import com.chimali.core.domain.eventsourcing.EventKind
import com.chimali.core.domain.eventsourcing.Snapshot
import com.chimali.core.domain.eventsourcing.vault.VaultCommand
import com.chimali.core.domain.eventsourcing.vault.VaultDecider
import com.chimali.core.domain.eventsourcing.vault.VaultEvent
import com.chimali.core.domain.eventsourcing.vault.VaultState
import com.chimali.core.domain.repository.EventStoreRepository
import com.chimali.core.domain.repository.SnapshotRepository
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.every
import io.mockk.mockk
import java.util.UUID
import kotlinx.coroutines.test.runTest
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Unit tests for VaultAggregateServiceImpl.
 *
 * Traceability:
 * - NFR-ARCH-050: Core aggregates (VaultEntry) utilize Event Sourcing, Decider fold reconstruction,
 *   temporal queries (asOf), snapshot hydration, and optimistic concurrency retry.
 * - NFR-SEC-041: Sensitive memory zeroization on state transitions.
 */
class VaultAggregateServiceImplTest {
    private val eventStoreRepository = mockk<EventStoreRepository>()
    private val snapshotRepository =
        mockk<SnapshotRepository> {
            coEvery { getLatest<com.chimali.core.domain.eventsourcing.vault.VaultState>(any(), any()) } returns
                Result.success(null)
        }
    private val service: AggregateService<VaultCommand, VaultState> =
        VaultAggregateServiceImpl(eventStoreRepository, snapshotRepository)
    private val aggregateId = UUID.randomUUID().toString()

    // Requirement: NFR-ARCH-050 (State reconstruction from event stream)
    @Req("NFR-ARCH-050")
    @Test
    fun `getState should hydrate state from events`() =
        runTest {
            val events =
                listOf(
                    VaultEvent.Created(
                        aggregateId,
                        1,
                        kotlinx.datetime.Clock.System
                            .now(),
                        "type",
                        "title",
                        byteArrayOf(1),
                        "identity",
                    ),
                    VaultEvent.Updated(
                        aggregateId,
                        2,
                        kotlinx.datetime.Clock.System
                            .now(),
                        "title updated",
                        null,
                    ),
                )
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any()) } returns
                Result.success(events)

            withClearedState(service.getState(aggregateId).getOrThrow()) { state ->
                assertTrue(state.title.contentEquals("title updated".toCharArray()))
                assertEquals(2L, state.sequenceNumber)
            }
        }

    // Requirement: NFR-ARCH-050 (Snapshot read failures fall back to event history)
    @Req("NFR-ARCH-050")
    @Test
    fun `getState falls back to event history when snapshot lookup fails`() =
        runTest {
            val event =
                VaultEvent.Created(
                    aggregateId,
                    1L,
                    kotlinx.datetime.Clock.System
                        .now(),
                    "login",
                    "fallback title",
                    byteArrayOf(3, 4),
                    "identity",
                )
            coEvery { snapshotRepository.getLatest<VaultState>(EventKind.VAULT_ENTRY, aggregateId) } returns
                Result.failure(IllegalStateException("snapshot unavailable"))
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, null) } returns
                Result.success(listOf(event))

            withClearedState(service.getState(aggregateId).getOrThrow()) { state ->
                assertEquals(1L, state.sequenceNumber)
                assertTrue(state.title.contentEquals("fallback title".toCharArray()))
                assertTrue(state.payload.contentEquals(byteArrayOf(3, 4)))
            }
            assertTrue(event.title.all { it == '\u0000' })
            assertTrue(event.payload.all { it == 0.toByte() })
        }

    // Requirement: NFR-ARCH-050 (Temporal query / historical state reconstruction)
    @Req("NFR-ARCH-050")
    @Test
    fun `getState with asOf should reconstruct state at specific point in time`() =
        runTest {
            val t1 = kotlinx.datetime.Instant.parse("2026-05-13T00:00:00Z")
            val t2 = kotlinx.datetime.Instant.parse("2026-05-13T01:00:00Z")
            val events =
                listOf(
                    VaultEvent.Created(aggregateId, 1, t1, "type", "title 1", byteArrayOf(1), "identity"),
                    VaultEvent.Updated(aggregateId, 2, t2, "title 2", null),
                )

            // Mocking getEvents to filter by timestamp
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, t1) } returns
                Result.success(listOf(events[0]))
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, t2) } returns
                Result.success(events)

            withClearedState(service.getState(aggregateId, t1).getOrThrow()) { stateAtT1 ->
                assertTrue(stateAtT1.title.contentEquals("title 1".toCharArray()))
                assertEquals(1L, stateAtT1.sequenceNumber)
            }
            withClearedState(service.getState(aggregateId, t2).getOrThrow()) { stateAtT2 ->
                assertTrue(stateAtT2.title.contentEquals("title 2".toCharArray()))
                assertEquals(2L, stateAtT2.sequenceNumber)
            }
        }

    // Requirement: NFR-ARCH-050 (Optimistic concurrency retry on conflict)
    @Req("NFR-ARCH-050", "NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `execute should retry on optimistic concurrency failure`() =
        runTest {
            val commandPayload = byteArrayOf(0x41, 0x42)
            val command = VaultCommand.Create(aggregateId, "type", "title", commandPayload, "identity")
            val appendedEvents = mutableListOf<VaultEvent.Created>()
            val payloadsSeenAtAppend = mutableListOf<List<Byte>>()

            coEvery {
                eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any())
            } returns Result.success(emptyList())
            coEvery { eventStoreRepository.append(EventKind.VAULT_ENTRY, any()) } coAnswers {
                val event = secondArg<List<VaultEvent>>().single() as VaultEvent.Created
                appendedEvents += event
                payloadsSeenAtAppend += event.payload.toList()
                if (appendedEvents.size == 1) {
                    Result.failure(RuntimeException("Concurrency error"))
                } else {
                    Result.success(Unit)
                }
            }

            withClearedState(service.execute(aggregateId, command).getOrThrow()) { state ->
                assertTrue(state.title.contentEquals("title".toCharArray()))
                assertEquals(1L, state.sequenceNumber)
                assertTrue(state.payload.contentEquals(byteArrayOf(0x41, 0x42)))
            }
            assertEquals(List(2) { listOf<Byte>(0x41, 0x42) }, payloadsSeenAtAppend)
            assertTrue(command.title.all { it == '\u0000' })
            assertTrue(commandPayload.all { it == 0.toByte() })
            assertTrue(appendedEvents.all { event -> event.title.all { it == '\u0000' } })
            assertTrue(appendedEvents.all { event -> event.payload.all { it == 0.toByte() } })
            coVerify(exactly = 0) { snapshotRepository.save(EventKind.VAULT_ENTRY, any<Snapshot<VaultState>>()) }
        }

    // Requirement: NFR-ARCH-050 (Bounded retry exhaustion)
    @Req("NFR-ARCH-050", "NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `execute returns failure when all retries are exhausted`() =
        runTest {
            val commandPayload = byteArrayOf(0x31, 0x32)
            val command = VaultCommand.Create(aggregateId, "type", "title", commandPayload, "identity")
            val marker = "SYNTHETIC-VAULT-DB-ERROR-MARKER"
            val appendedEvents = mutableListOf<VaultEvent.Created>()
            val payloadsSeenAtAppend = mutableListOf<List<Byte>>()

            coEvery {
                eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any())
            } returns Result.success(emptyList())
            coEvery {
                eventStoreRepository.append(EventKind.VAULT_ENTRY, any())
            } coAnswers {
                val event = secondArg<List<VaultEvent>>().single() as VaultEvent.Created
                appendedEvents += event
                payloadsSeenAtAppend += event.payload.toList()
                Result.failure(RuntimeException("Database lock $marker"))
            }

            val result = service.execute(aggregateId, command)

            assertTrue(result.isFailure)
            val returnedFailure = result.exceptionOrNull()
            assertEquals(
                "Aggregate command execution failed after retries",
                returnedFailure?.message,
            )
            assertNull(returnedFailure?.cause)
            assertFalse(returnedFailure?.message?.contains(marker) == true)
            coVerify(exactly = 3) { eventStoreRepository.append(EventKind.VAULT_ENTRY, any()) }
            assertEquals(List(3) { listOf<Byte>(0x31, 0x32) }, payloadsSeenAtAppend)
            assertTrue(command.title.all { it == '\u0000' })
            assertTrue(commandPayload.all { it == 0.toByte() })
            assertTrue(appendedEvents.all { event -> event.title.all { it == '\u0000' } })
            assertTrue(appendedEvents.all { event -> event.payload.all { it == 0.toByte() } })
            coVerify(exactly = 0) { snapshotRepository.save(EventKind.VAULT_ENTRY, any<Snapshot<VaultState>>()) }
        }

    // Requirement: NFR-SEC-041 (Sensitive memory cleanup when execution is cancelled)
    @Req("NFR-ARCH-050", "NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `execute clears command and event payloads when append is cancelled`() =
        runTest {
            val commandPayload = byteArrayOf(0x51, 0x52)
            val command = VaultCommand.Create(aggregateId, "type", "title", commandPayload, "identity")
            val states = mutableListOf<VaultState>()
            lateinit var appendedEvent: VaultEvent.Created
            val decider = mockk<VaultDecider>()
            every { decider.initialState } returns VaultState()
            every { decider.evolve(any(), any()) } answers {
                VaultDecider().evolve(firstArg(), secondArg())
            }
            every { decider.decide(any(), any()) } answers {
                states += firstArg<VaultState>()
                VaultDecider().decide(firstArg(), secondArg())
            }
            val cancelService = VaultAggregateServiceImpl(eventStoreRepository, snapshotRepository, decider)
            coEvery {
                eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any())
            } returns
                Result.success(
                    listOf(
                        VaultEvent.Created(
                            aggregateId,
                            1,
                            kotlinx.datetime.Clock.System
                                .now(),
                            "type",
                            "prior title",
                            byteArrayOf(1, 2),
                            "identity",
                        ),
                    ),
                )
            coEvery { eventStoreRepository.append(EventKind.VAULT_ENTRY, any()) } coAnswers {
                appendedEvent = secondArg<List<VaultEvent>>().single() as VaultEvent.Created
                throw kotlinx.coroutines.CancellationException("synthetic cancellation")
            }

            var cancellationPropagated = false
            try {
                cancelService.execute(aggregateId, command)
            } catch (_: kotlinx.coroutines.CancellationException) {
                cancellationPropagated = true
            }

            assertTrue(cancellationPropagated)
            assertTrue(command.title.all { it == '\u0000' })
            assertTrue(commandPayload.all { it == 0.toByte() })
            assertTrue(states.single().title.all { it == '\u0000' })
            assertTrue(states.single().payload.all { it == 0.toByte() })
            assertTrue(appendedEvent.title.all { it == '\u0000' })
            assertTrue(appendedEvent.payload.all { it == 0.toByte() })
            coVerify(exactly = 0) { snapshotRepository.save(EventKind.VAULT_ENTRY, any<Snapshot<VaultState>>()) }
        }

    // Requirement: NFR-SEC-041 (Owned vault state cleanup)
    @Req("NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `clearing vault state erases title and payload buffers`() {
        val state =
            VaultState(
                id = aggregateId,
                type = "type",
                title = "sensitive title",
                payload = byteArrayOf(0x61, 0x62),
                identityId = "identity",
            )

        state.clearSensitiveMemory()

        assertTrue(state.title.all { it == '\u0000' })
        assertTrue(state.payload.all { it == 0.toByte() })
    }

    // Requirement: NFR-ARCH-050 (State read failure propagation)
    @Req("NFR-ARCH-050", "NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `execute returns early failure when getState fails`() =
        runTest {
            val command = VaultCommand.Create(aggregateId, "type", "title", byteArrayOf(1), "identity")
            val causeMarker = IllegalStateException("synthetic read cause marker")
            val readFailure = IllegalStateException("synthetic read failure marker", causeMarker)

            coEvery {
                eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any())
            } returns Result.failure(readFailure)

            val result = service.execute(aggregateId, command)

            assertTrue(result.isFailure)
            assertEquals("Vault aggregate event retrieval failed", result.exceptionOrNull()?.message)
            assertNull(result.exceptionOrNull()?.cause)
            assertFalse(result.exceptionOrNull() === readFailure)
            assertFalse(result.exceptionOrNull()?.message?.contains("synthetic") == true)
        }

    // Requirement: NFR-ARCH-050 (Snapshot replay failure propagation)
    @Req("NFR-ARCH-050", "NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `getState snapshot replay failure discards repository cause and clears snapshot state`() =
        runTest {
            val snapshotState =
                VaultState(
                    id = aggregateId,
                    type = "login",
                    title = "synthetic title",
                    payload = byteArrayOf(1, 2, 3),
                    identityId = "synthetic identity",
                    sequenceNumber = 1L,
                )
            val snapshot =
                Snapshot(
                    aggregateId = aggregateId,
                    sequenceNumber = 1L,
                    state = snapshotState,
                    timestamp =
                        kotlinx.datetime.Clock.System
                            .now(),
                )
            val causeMarker = IllegalStateException("synthetic replay cause marker")
            val replayFailure = IllegalStateException("synthetic replay failure marker", causeMarker)
            coEvery {
                snapshotRepository.getLatest<VaultState>(EventKind.VAULT_ENTRY, aggregateId)
            } returns Result.success(snapshot)
            coEvery {
                eventStoreRepository.getEventsFrom(EventKind.VAULT_ENTRY, aggregateId, 1L)
            } returns Result.failure(replayFailure)

            val result = service.getState(aggregateId)

            assertTrue(result.isFailure)
            assertEquals("Vault aggregate event retrieval failed", result.exceptionOrNull()?.message)
            assertNull(result.exceptionOrNull()?.cause)
            assertTrue(snapshotState.title.all { it == '\u0000' })
            assertTrue(snapshotState.payload.all { it == 0.toByte() })
        }

    // Requirement: NFR-ARCH-050 (Cancellation is not a repository failure)
    @Req("NFR-ARCH-050", "NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `getState propagates cancellation represented as repository failure result`() =
        runTest {
            val cancellation = kotlinx.coroutines.CancellationException("synthetic read cancellation")
            coEvery { snapshotRepository.getLatest<VaultState>(EventKind.VAULT_ENTRY, aggregateId) } returns
                Result.failure(cancellation)

            var propagated = false
            try {
                service.getState(aggregateId)
            } catch (_: kotlinx.coroutines.CancellationException) {
                propagated = true
            }

            assertTrue(propagated)
            coVerify(exactly = 0) { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any()) }
        }

    // Requirement: NFR-ARCH-050 (Snapshot generation at interval threshold)
    @Req("NFR-ARCH-050")
    @Test
    fun `execute saves snapshot when sequence number reaches snapshot threshold`() =
        runTest {
            val events =
                listOf(
                    VaultEvent.Created(
                        aggregateId,
                        19L,
                        kotlinx.datetime.Clock.System
                            .now(),
                        "login",
                        "title",
                        byteArrayOf(1),
                        "id1",
                    ),
                )
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any()) } returns
                Result.success(events)
            coEvery { eventStoreRepository.append(EventKind.VAULT_ENTRY, any()) } returns Result.success(Unit)
            coEvery { snapshotRepository.save(EventKind.VAULT_ENTRY, any<Snapshot<VaultState>>()) } returns
                Result.success(Unit)

            val command = VaultCommand.Update(aggregateId, "new title", null)
            val result = service.execute(aggregateId, command)

            assertTrue(result.isSuccess)
            withClearedState(result.getOrThrow()) { assertEquals(20L, it.sequenceNumber) }
            coVerify(exactly = 1) { snapshotRepository.save(EventKind.VAULT_ENTRY, any<Snapshot<VaultState>>()) }
        }

    // Requirement: NFR-SEC-041 (State ownership remains local when snapshot persistence fails)
    @Req("NFR-ARCH-050", "NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `execute clears evolved state when snapshot persistence throws`() =
        runTest {
            lateinit var snapshotState: VaultState
            val initialEvent =
                VaultEvent.Created(
                    aggregateId,
                    19L,
                    kotlinx.datetime.Clock.System
                        .now(),
                    "login",
                    "prior title",
                    byteArrayOf(1),
                    "id1",
                )
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any()) } returns
                Result.success(listOf(initialEvent))
            coEvery { eventStoreRepository.append(EventKind.VAULT_ENTRY, any()) } returns Result.success(Unit)
            val snapshotCause = IllegalStateException("synthetic snapshot cause marker")
            coEvery { snapshotRepository.save(EventKind.VAULT_ENTRY, any<Snapshot<VaultState>>()) } coAnswers {
                snapshotState = secondArg<Snapshot<VaultState>>().state
                throw IllegalStateException("synthetic snapshot exception marker", snapshotCause)
            }

            val command = VaultCommand.Update(aggregateId, "new title", null)
            val result = service.execute(aggregateId, command)

            assertTrue(result.isFailure)
            assertEquals("Vault aggregate command execution failed", result.exceptionOrNull()?.message)
            assertNull(result.exceptionOrNull()?.cause)
            assertFalse(result.exceptionOrNull()?.message?.contains("synthetic") == true)
            assertTrue(snapshotState.title.all { it == '\u0000' })
            assertTrue(snapshotState.payload.all { it == 0.toByte() })
            assertTrue(initialEvent.title.all { it == '\u0000' })
            assertTrue(initialEvent.payload.all { it == 0.toByte() })
            assertTrue(command.title?.all { it == '\u0000' } == true)
            coVerify(exactly = 1) { snapshotRepository.save(EventKind.VAULT_ENTRY, any<Snapshot<VaultState>>()) }
        }

    // Requirement: NFR-ARCH-050 (No-op command execution bypasses append)
    @Req("NFR-ARCH-050")
    @Test
    fun `execute returns current state without append when decider yields no events`() =
        runTest {
            val events =
                listOf(
                    VaultEvent.Created(
                        aggregateId,
                        1L,
                        kotlinx.datetime.Clock.System
                            .now(),
                        "login",
                        "title",
                        byteArrayOf(1),
                        "id1",
                    ),
                )
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any()) } returns
                Result.success(events)

            val mockDecider = mockk<VaultDecider>()
            every { mockDecider.initialState } returns VaultState()
            every { mockDecider.evolve(any<VaultState>(), any<VaultEvent>()) } answers {
                VaultDecider().evolve(firstArg(), secondArg())
            }
            every { mockDecider.decide(any<VaultState>(), any<VaultCommand>()) } returns emptyList<VaultEvent>()

            val customService = VaultAggregateServiceImpl(eventStoreRepository, snapshotRepository, mockDecider)
            val command = VaultCommand.Update(aggregateId, "same title", null)
            val result = customService.execute(aggregateId, command)

            assertTrue(result.isSuccess)
            withClearedState(result.getOrThrow()) { state ->
                assertTrue(state.title.contentEquals("title".toCharArray()))
                assertTrue(state.payload.contentEquals(byteArrayOf(1)))
            }
            assertTrue(events.single().title.all { it == '\u0000' })
            assertTrue(events.single().payload.all { it == 0.toByte() })
            coVerify(exactly = 0) {
                eventStoreRepository.append(
                    any<EventKind>(),
                    any<List<com.chimali.core.domain.eventsourcing.DomainEvent>>(),
                )
            }
        }

    @Req("NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `execute clears owned state and events when append throws`() =
        runTest {
            val states = mutableListOf<VaultState>()
            val generatedEvents = mutableListOf<VaultEvent.Updated>()
            val decider = mockk<VaultDecider>()
            every { decider.initialState } returns VaultState()
            every { decider.evolve(any(), any()) } answers {
                VaultDecider().evolve(firstArg(), secondArg())
            }
            every { decider.decide(any(), any()) } answers {
                states += firstArg<VaultState>()
                VaultEvent
                    .Updated(
                        aggregateId,
                        2,
                        kotlinx.datetime.Clock.System
                            .now(),
                        "new title".toCharArray(),
                        byteArrayOf(8, 9),
                    ).also(generatedEvents::add)
                    .let(::listOf)
            }
            val service = VaultAggregateServiceImpl(eventStoreRepository, snapshotRepository, decider)
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any()) } returns
                Result.success(
                    listOf(
                        VaultEvent.Created(
                            aggregateId,
                            1,
                            kotlinx.datetime.Clock.System
                                .now(),
                            "type",
                            "prior title",
                            byteArrayOf(1, 2),
                            "identity",
                        ),
                    ),
                )
            val appendCause = IllegalStateException("synthetic append cause marker")
            coEvery { eventStoreRepository.append(EventKind.VAULT_ENTRY, any()) } throws
                IllegalStateException("synthetic append exception marker", appendCause)
            val command = VaultCommand.Create(aggregateId, "type", "command title", byteArrayOf(4, 5), "identity")

            val result = service.execute(aggregateId, command)

            assertTrue(result.isFailure)
            assertEquals("Vault aggregate command execution failed", result.exceptionOrNull()?.message)
            assertNull(result.exceptionOrNull()?.cause)
            assertTrue(states.isNotEmpty())
            assertTrue(states.all { it.title.all { char -> char == '\u0000' } })
            assertTrue(states.all { it.payload.all { byte -> byte == 0.toByte() } })
            assertTrue(generatedEvents.all { it.title?.all { char -> char == '\u0000' } == true })
            assertTrue(generatedEvents.all { it.payload?.all { byte -> byte == 0.toByte() } == true })
            assertTrue(command.title.all { it == '\u0000' })
            assertTrue(command.payload.all { it == 0.toByte() })
            coVerify(exactly = 0) { snapshotRepository.save(EventKind.VAULT_ENTRY, any<Snapshot<VaultState>>()) }
        }

    @Req("NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `execute clears owned state when decider throws before append`() =
        runTest {
            lateinit var observedState: VaultState
            val decider = mockk<VaultDecider>()
            every { decider.initialState } returns VaultState()
            every { decider.evolve(any(), any()) } answers {
                VaultDecider().evolve(firstArg(), secondArg())
            }
            every { decider.decide(any(), any()) } answers {
                observedState = firstArg()
                throw IllegalArgumentException("invalid command")
            }
            val service = VaultAggregateServiceImpl(eventStoreRepository, snapshotRepository, decider)
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any()) } returns
                Result.success(
                    listOf(
                        VaultEvent.Created(
                            aggregateId,
                            1,
                            kotlinx.datetime.Clock.System
                                .now(),
                            "type",
                            "prior title",
                            byteArrayOf(1, 2),
                            "identity",
                        ),
                    ),
                )
            val command = VaultCommand.Create(aggregateId, "type", "command title", byteArrayOf(4, 5), "identity")

            val result = service.execute(aggregateId, command)

            assertTrue(result.isFailure)
            assertEquals("Vault aggregate command execution failed", result.exceptionOrNull()?.message)
            assertNull(result.exceptionOrNull()?.cause)
            assertTrue(observedState.title.all { it == '\u0000' })
            assertTrue(observedState.payload.all { it == 0.toByte() })
            assertTrue(command.title.all { it == '\u0000' })
            assertTrue(command.payload.all { it == 0.toByte() })
            coVerify(exactly = 0) { eventStoreRepository.append(EventKind.VAULT_ENTRY, any()) }
        }

    @Req("NFR-SEC-041", "TR-AUTH-031")
    @Test
    fun `execute preserves state when decider returns the same owned instance`() =
        runTest {
            val initialState =
                VaultState(
                    id = aggregateId,
                    type = "login",
                    title = "existing title",
                    payload = byteArrayOf(1, 2),
                    identityId = "identity",
                    sequenceNumber = 1,
                )
            val event =
                VaultEvent.Updated(
                    aggregateId,
                    2,
                    kotlinx.datetime.Clock.System
                        .now(),
                    "new title",
                    byteArrayOf(3, 4),
                )
            val decider = mockk<VaultDecider>()
            every { decider.initialState } returns initialState
            every { decider.evolve(any(), any()) } answers { firstArg() }
            every { decider.decide(any(), any()) } returns listOf(event)
            coEvery { eventStoreRepository.getEvents(EventKind.VAULT_ENTRY, aggregateId, any()) } returns
                Result.success(emptyList())
            coEvery { eventStoreRepository.append(EventKind.VAULT_ENTRY, any()) } returns Result.success(Unit)

            val serviceUnderTest = VaultAggregateServiceImpl(eventStoreRepository, snapshotRepository, decider)
            val result = serviceUnderTest.execute(aggregateId, VaultCommand.Update(aggregateId, "new title", null))

            assertTrue(result.isSuccess)
            withClearedState(result.getOrThrow()) { state ->
                assertTrue(state === initialState)
                assertTrue(initialState.title.contentEquals("existing title".toCharArray()))
                assertTrue(initialState.payload.contentEquals(byteArrayOf(1, 2)))
            }
            assertTrue(event.title?.all { it == '\u0000' } == true)
            assertTrue(event.payload?.all { it == 0.toByte() } == true)
        }
}

private inline fun <T> withClearedState(
    state: VaultState,
    block: (VaultState) -> T,
): T =
    try {
        block(state)
    } finally {
        state.clearSensitiveMemory()
    }
