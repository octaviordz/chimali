package com.chimali.fido2.domain.coordinator

import com.chimali.core.events.Fido2Event
import com.chimali.core.events.Fido2EventBus
import com.chimali.fido2.domain.usecase.SavePairedDeviceUseCase
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.CoroutineStart
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.launch
import org.koin.core.annotation.Single

/**
 * Singleton coordinator that listens to FIDO2 events across the application
 * and performs side-effects (like tracking paired devices).
 * Operates independently of the Bluetooth transport lifecycle.
 */
@Single
class PairedDeviceEventCoordinator(
    private val fido2EventBus: Fido2EventBus,
    private val savePairedDeviceUseCase: SavePairedDeviceUseCase,
) : AutoCloseable {
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.IO)

    init {
        // Subscribe synchronously before construction returns so a successful
        // interaction cannot be lost between coordinator creation and publish.
        scope.launch(start = CoroutineStart.UNDISPATCHED) {
            fido2EventBus.events.collect { event ->
                when (event) {
                    is Fido2Event.InteractionSuccessful -> {
                        // Save the device as a tracked "Paired" host
                        savePairedDeviceUseCase(
                            macAddress = event.hostDeviceAddress,
                            name = event.hostDeviceName,
                            deviceClass = event.hostDeviceClass,
                        )
                    }
                }
            }
        }
    }

    /** Stops the event collector when its owning scope is closed (also used by tests). */
    override fun close() {
        scope.cancel()
    }
}
