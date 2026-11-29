package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import android.bluetooth.BluetoothManager
import android.bluetooth.BluetoothProfile
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import com.chimali.core.bluetooth.impl.BluetoothHidAuthenticatorImpl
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
class BluetoothHidAuthenticatorImplConfiguredT122DeviceTest {
    @Test
    fun profileProxyPermissionFailureUsesFixedConfiguredDiagnostic() {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_AUTHENTICATOR_INIT_PERMISSION_DETAIL_20261123"
        val fixed = "Bluetooth permission denied on init"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>(relaxed = true)
        val manager = mockk<BluetoothManager>()
        val adapter = mockk<BluetoothAdapter>()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.adapter } returns adapter
        every { adapter.getProfileProxy(context, any(), BluetoothProfile.HID_DEVICE) } throws
            SecurityException(marker)

        BluetoothHidAuthenticatorImpl(context)

        verify(exactly = 1) { adapter.getProfileProxy(context, any(), BluetoothProfile.HID_DEVICE) }
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed initialization diagnostic should reach the private writer", fixed in output)
        assertFalse("platform exception detail must not reach the private writer", marker in output)
        // The production call carries no Throwable to Kermit; validate the configured destinations
        // from the device's fresh Logcat capture and the private-file assertions above.
        assertTrue("configured writers should be installed", Logger.config.logWriterList.isNotEmpty())
    }
}
