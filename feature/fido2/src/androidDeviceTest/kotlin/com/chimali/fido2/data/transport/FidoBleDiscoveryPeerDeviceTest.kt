package com.chimali.fido2.data.transport

import android.Manifest
import android.os.Build
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.filters.SdkSuppress
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import com.chimali.core.common.annotation.Req
import java.util.UUID
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.delay
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertTrue
import org.junit.Assume.assumeTrue
import org.junit.Test
import org.junit.runner.RunWith

/** Test-only FIDO advertiser held open for a separate physical discovery scanner. */
@RunWith(AndroidJUnit4::class)
@SdkSuppress(minSdkVersion = 28)
@Req("FR-BLE-010", "TR-BLE-010")
class FidoBleDiscoveryPeerDeviceTest {
    @Test
    fun advertisesForSeparatePhysicalScannerWhenExplicitlyEnabled() =
        runBlocking {
            val instrumentation = InstrumentationRegistry.getInstrumentation()
            assumeTrue(
                "Set runFidoBleDiscoveryPeer=true only on the selected physical advertiser device.",
                InstrumentationRegistry.getArguments().getString("runFidoBleDiscoveryPeer") == "true",
            )

            val context = instrumentation.targetContext
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S) {
                setOf(context.packageName, instrumentation.context.packageName).forEach { packageName ->
                    instrumentation.uiAutomation.grantRuntimePermission(
                        packageName,
                        Manifest.permission.BLUETOOTH_ADVERTISE,
                    )
                    instrumentation.uiAutomation.grantRuntimePermission(
                        packageName,
                        Manifest.permission.BLUETOOTH_CONNECT,
                    )
                }
            }

            val scope = CoroutineScope(SupervisorJob() + Dispatchers.Default)
            val controller = NordicBleAdvertiserController(context, scope)
            try {
                val result = controller.startAdvertising(UUID.fromString(FIDO_SERVICE_UUID))
                assertTrue(
                    "FIDO discovery peer could not start advertising: ${result.exceptionOrNull()}",
                    result.isSuccess,
                )
                Logger.i { "$LOG_MARKER READY serviceUuid=$FIDO_SERVICE_UUID holdMs=$ADVERTISING_HOLD_MILLIS" }
                delay(ADVERTISING_HOLD_MILLIS)
                Logger.i { "$LOG_MARKER STOPPING serviceUuid=$FIDO_SERVICE_UUID" }
            } finally {
                controller.stopAdvertising()
                scope.cancel()
            }
        }

    private companion object {
        const val LOG_MARKER = "ChimaliBleDiscoveryPeer"
        const val FIDO_SERVICE_UUID = "0000fffd-0000-1000-8000-00805f9b34fb"
        const val ADVERTISING_HOLD_MILLIS = 20_000L
    }
}
