package com.chimali.fido2.domain.coordinator

import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.events.Fido2Event
import com.chimali.core.events.Fido2EventBus
import com.chimali.fido2.domain.model.PairedDevice
import com.chimali.fido2.domain.repository.PairedDeviceRepository
import com.chimali.fido2.domain.usecase.SavePairedDeviceUseCase
import kotlinx.coroutines.CompletableDeferred
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.emptyFlow
import kotlinx.coroutines.runBlocking
import kotlinx.coroutines.withTimeout
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertNotNull
import org.junit.jupiter.api.Assertions.assertTrue
import org.junit.jupiter.api.Test

class PairedDeviceEventCoordinatorTest {
    @Test
    fun successfulInteractionPersistsOnlySyntheticHostIdentity() =
        runBlocking {
            val eventBus = Fido2EventBus()
            val repository = RecordingPairedDeviceRepository()
            val coordinator =
                PairedDeviceEventCoordinator(
                    fido2EventBus = eventBus,
                    savePairedDeviceUseCase = SavePairedDeviceUseCase(repository, TimeProvider()),
                )
            val before = System.currentTimeMillis()

            try {
                eventBus.publish(
                    Fido2Event.InteractionSuccessful(
                        hostDeviceAddress = SYNTHETIC_MAC,
                        hostDeviceName = SYNTHETIC_NAME,
                        hostDeviceClass = SYNTHETIC_DEVICE_CLASS,
                    ),
                )

                val saved = withTimeout(TIMEOUT_MILLIS) { repository.savedDevice.await() }
                val after = System.currentTimeMillis()

                assertEquals(SYNTHETIC_MAC, saved.macAddress)
                assertEquals(SYNTHETIC_NAME, saved.name)
                assertEquals(SYNTHETIC_DEVICE_CLASS, saved.deviceClass)
                assertEquals(null, saved.alias)
                assertEquals(saved.lastUsedAt, saved.createdAt)
                assertTrue(saved.createdAt in before..after)
                assertEquals(1, repository.saveCalls)
            } finally {
                coordinator.close()
            }
        }

    @Test
    fun blankHostAddressIsRejectedWithoutRepositoryWrite() =
        runBlocking {
            val repository = RecordingPairedDeviceRepository()
            val result =
                SavePairedDeviceUseCase(repository, TimeProvider())(
                    macAddress = "   ",
                    name = SYNTHETIC_NAME,
                    deviceClass = SYNTHETIC_DEVICE_CLASS,
                )

            assertTrue(result is Outcome.Error<DomainError>)
            assertNotNull((result as Outcome.Error<DomainError>).error)
            assertEquals(0, repository.saveCalls)
        }

    private class RecordingPairedDeviceRepository : PairedDeviceRepository {
        val savedDevice = CompletableDeferred<PairedDevice>()
        var saveCalls = 0
            private set

        override fun getAllPairedDevices(): Flow<List<PairedDevice>> = emptyFlow()

        override suspend fun saveDevice(device: PairedDevice): Outcome<Unit, DomainError> {
            saveCalls += 1
            savedDevice.complete(device)
            return Outcome.Success(Unit)
        }

        override suspend fun deleteDevice(macAddress: String): Outcome<Unit, DomainError> = Outcome.Success(Unit)

        override suspend fun updateAlias(
            macAddress: String,
            alias: String?,
        ): Outcome<Unit, DomainError> = Outcome.Success(Unit)
    }

    private companion object {
        const val SYNTHETIC_MAC = "02:00:00:00:00:01"
        const val SYNTHETIC_NAME = "Synthetic FIDO host"
        const val SYNTHETIC_DEVICE_CLASS = 0x0100
        const val TIMEOUT_MILLIS = 5_000L
    }
}
