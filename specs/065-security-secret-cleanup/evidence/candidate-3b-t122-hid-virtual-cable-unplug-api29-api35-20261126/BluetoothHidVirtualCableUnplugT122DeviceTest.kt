package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothDevice
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidVirtualCableUnplugT122DeviceTest {
    @Test
    fun unplugCallbackUsesFixedDebugLabelAndOmitsHostAddress() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)

        val hostMarker = "SEC065_T122_VIRTUAL_UNPLUG_HOST_MARKER_20261126"
        val host = mockk<BluetoothDevice>(relaxed = true) {
            every { address } returns hostMarker
        }
        val owner = mockk<BluetoothHidCallbackOwner>(relaxed = true) {
            every { connectedDevice } returns host
            every { sessionLock } returns Any()
        }
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startOffset = if (logFile.isFile) logFile.length().toInt() else 0

        BluetoothHidCallbackCoordinator(owner).hidCallback.onVirtualCableUnplug(host)

        verify(exactly = 1) { owner.advanceSessionGeneration() }
        verify(exactly = 1) { owner.discardQueuedIncomingReports() }
        verify(exactly = 1) { owner.publishSessionState(HidConnectionState.Advertising) }
        assertTrue("configured private output should exist", logFile.isFile)
        val appended = logFile.readText().drop(startOffset)
        assertFalse("DEBUG label must be filtered from the INFO-and-higher private writer", "onVirtualCableUnplug" in appended)
        assertFalse("host address must not reach private output", hostMarker in appended)
    }
}
