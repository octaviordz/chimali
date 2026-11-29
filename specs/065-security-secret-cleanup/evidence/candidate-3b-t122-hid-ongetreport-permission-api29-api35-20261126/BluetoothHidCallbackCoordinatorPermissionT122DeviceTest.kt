package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothHidDevice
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
class BluetoothHidCallbackCoordinatorPermissionT122DeviceTest {
    @Test
    fun getReportPermissionFailureWritesOnlyFixedLabelToConfiguredPrivateOutput() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)

        val hostMarker = "SEC065_T122_HID_HOST_PERMISSION_MARKER_20261126"
        val exceptionMarker = "SEC065_T122_HID_EXCEPTION_PERMISSION_MARKER_20261126"
        val host = mockk<BluetoothDevice>(relaxed = true) {
            every { address } returns hostMarker
        }
        val hid = mockk<BluetoothHidDevice>(relaxed = true)
        every { hid.replyReport(host, any(), any(), any()) } answers {
            throw SecurityException(exceptionMarker)
        }
        val owner = mockk<BluetoothHidCallbackOwner>(relaxed = true) {
            every { hidDevice } returns hid
        }

        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val startOffset = if (logFile.isFile) logFile.length().toInt() else 0
        BluetoothHidCallbackCoordinator(owner).hidCallback.onGetReport(
            host,
            BluetoothHidDevice.REPORT_TYPE_INPUT,
            7,
            64,
        )

        verify(exactly = 1) {
            hid.replyReport(host, BluetoothHidDevice.REPORT_TYPE_INPUT, 7, any())
        }
        assertTrue("configured private output should be created", logFile.isFile)
        val appended = logFile.readText().drop(startOffset)
        assertTrue(
            "fixed permission-denial label should reach configured private output",
            "onGetReport: BLUETOOTH_CONNECT permission denied" in appended,
        )
        assertFalse("host address must not reach private output", hostMarker in appended)
        assertFalse("exception detail must not reach private output", exceptionMarker in appended)
    }
}
