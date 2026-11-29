package com.chimali.fido2.bluetooth

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import java.io.File
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidCallbackCoordinatorConfiguredT122DeviceTest {
    @Test
    fun diagnosticSnapshotUsesFixedConfiguredOutputWithoutHostAddress() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val addressMarker = "02:65:12:2A:29:35"
        val hid = mockk<android.bluetooth.BluetoothHidDevice>(relaxed = true)
        val host = mockk<android.bluetooth.BluetoothDevice> {
            every { address } returns addressMarker
        }
        val owner = mockk<BluetoothHidCallbackOwner>(relaxed = true) {
            every { hidDevice } returns hid
            every { connectedDevice } returns host
            every { pendingBondDevice } returns host
        }
        BluetoothHidCallbackCoordinator(owner).logDiagnosticSnapshot()

        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        assertTrue("configured private writer should contain the fixed snapshot label", logFile.isFile)
        val output = logFile.readText()
        assertTrue("fixed snapshot label should reach the private writer", "[DIAG] HID diagnostic snapshot captured" in output)
        assertTrue("paired host address must not reach the private writer", addressMarker !in output)
    }
}
