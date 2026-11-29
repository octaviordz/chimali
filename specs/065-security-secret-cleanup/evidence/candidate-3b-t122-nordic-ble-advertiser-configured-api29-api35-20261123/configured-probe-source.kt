package com.chimali.fido2.data.transport

import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import java.io.File
import java.util.UUID
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.runBlocking
import no.nordicsemi.android.kotlin.ble.advertiser.BleAdvertiser
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class NordicBleAdvertiserControllerConfiguredT122DeviceTest {
    @Test
    fun startupFailureDiagnosticsUseFixedConfiguredMessages() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")

        val factoryMarker = "SEC065_T122_NORDIC_FACTORY_EXCEPTION_20261123"
        val factoryOldLength = if (logFile.isFile) logFile.length() else 0L
        val factoryFailure = IllegalStateException(factoryMarker)
        val factoryController =
            NordicBleAdvertiserController(mockk<Context>(relaxed = true), this) {
                throw factoryFailure
            }
        val factoryResult = factoryController.startAdvertising(UUID(0L, 1L))
        val factoryOutput = logFile.readText().drop(factoryOldLength.toInt())
        assertTrue("factory failure should remain a retryable result", factoryResult.isFailure)
        assertEquals(factoryFailure, factoryResult.exceptionOrNull())
        assertTrue("fixed factory diagnostic should reach private writer", "NordicBleAdvertiserController: Failed to start advertising" in factoryOutput)
        assertFalse("factory exception detail must not reach private writer", factoryMarker in factoryOutput)

        val flowMarker = "SEC065_T122_NORDIC_FLOW_EXCEPTION_20261123"
        val flowOldLength = logFile.length()
        val advertiser = mockk<BleAdvertiser>()
        every { advertiser.advertise(any()) } returns flow { throw IllegalStateException(flowMarker) }
        val flowController =
            NordicBleAdvertiserController(mockk<Context>(relaxed = true), this) { advertiser }
        val flowResult = flowController.startAdvertising(UUID(0L, 2L))
        val flowOutput = logFile.readText().drop(flowOldLength.toInt())
        assertTrue("flow failure should remain a retryable result", flowResult.isFailure)
        assertEquals(flowMarker, flowResult.exceptionOrNull()?.message)
        assertTrue("fixed flow diagnostic should reach private writer", "NordicBleAdvertiserController: Advertising failed or interrupted" in flowOutput)
        assertFalse("flow exception detail must not reach private writer", flowMarker in flowOutput)
    }
}
