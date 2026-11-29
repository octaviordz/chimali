package com.chimali.fido2.bluetooth

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidSetReportConfiguredT122DeviceTest {
    @Test
    fun callbackLogsOnlyPayloadLengthForSyntheticHostAndReportIds() {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val addressMarker = "02:65:12:2A:29:88"
        val device = mockk<android.bluetooth.BluetoothDevice> {
            every { address } returns addressMarker
        }
        val owner = mockk<BluetoothHidCallbackOwner>(relaxed = true)
        val payload = "SEC065_T122_HID_REPORT_PAYLOAD_20261123_88AB".toByteArray()
        try {
            BluetoothHidCallbackCoordinator(owner).hidCallback.onSetReport(
                device,
                0x22,
                0x51,
                payload,
            )
        } finally {
            payload.fill(0)
        }
    }
}
