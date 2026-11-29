package com.chimali.fido2.data.transport

import android.bluetooth.BluetoothGattServer
import android.bluetooth.BluetoothManager
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidGattHostServiceRegistrationT122DeviceTest {
    @Test
    fun serviceRegistrationPermissionFailureUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_GATT_SERVICE_REGISTRATION_PERMISSION_20261124"
        val fixed = "AndroidFidoBleGattServerHost: GATT server startup failed"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>()
        val manager = mockk<BluetoothManager>()
        val server = mockk<BluetoothGattServer>(relaxed = true)
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.openGattServer(context, any()) } returns server
        every { server.addService(any()) } throws SecurityException(marker)

        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())
        val result = host.start(
            onPacketReceived = {},
            onNotificationSent = { _, _ -> },
            onConnectionStateChanged = { _, _, _ -> },
            onAuthenticationFailure = {},
        )

        assertTrue("service registration should return a failure", result.isFailure)
        assertTrue("the injected service-registration exception should reach the caller", result.exceptionOrNull() is SecurityException)
        assertEquals(marker, result.exceptionOrNull()?.message)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed startup diagnostic should reach the private writer", fixed in output)
        assertFalse("provider exception detail must not reach the private writer", marker in output)
    }
}
