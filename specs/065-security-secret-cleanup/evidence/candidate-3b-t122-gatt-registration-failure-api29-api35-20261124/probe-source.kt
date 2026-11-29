package com.chimali.fido2.data.transport

import android.bluetooth.BluetoothGatt
import android.bluetooth.BluetoothGattServer
import android.bluetooth.BluetoothGattServerCallback
import android.bluetooth.BluetoothGattService
import android.bluetooth.BluetoothManager
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import io.mockk.slot
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidGattHostRegistrationFailureT122DeviceTest {
    @Test
    fun addServiceFalseUsesFixedConfiguredStartupDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val fixed = "AndroidFidoBleGattServerHost: GATT server startup failed"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>()
        val manager = mockk<BluetoothManager>()
        val server = mockk<BluetoothGattServer>(relaxed = true)
        val callback = slot<BluetoothGattServerCallback>()
        val service = slot<BluetoothGattService>()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.openGattServer(context, capture(callback)) } returns server
        every { server.addService(capture(service)) } returns false
        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())

        val result = host.start({}, { _, _ -> }, { _, _, _ -> }, {})

        assertFalse(result.isSuccess)
        assertNotNull(result.exceptionOrNull())
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed startup warning should reach the configured private writer", fixed in output)
        assertFalse("GATT service UUID must not reach private output", service.captured.uuid.toString() in output)
    }

    @Test
    fun failedServiceAddedStatusUsesFixedConfiguredStartupDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val fixed = "AndroidFidoBleGattServerHost: GATT server startup failed"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>()
        val manager = mockk<BluetoothManager>()
        val server = mockk<BluetoothGattServer>(relaxed = true)
        val callback = slot<BluetoothGattServerCallback>()
        val service = slot<BluetoothGattService>()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.openGattServer(context, capture(callback)) } returns server
        every { server.addService(capture(service)) } answers {
            callback.captured.onServiceAdded(777, service.captured)
            true
        }
        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())

        val result = host.start({}, { _, _ -> }, { _, _, _ -> }, {})

        assertFalse(result.isSuccess)
        val failureText = result.exceptionOrNull()?.message.orEmpty()
        assertTrue("caller should receive the platform status detail", "777" in failureText)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed startup warning should reach the configured private writer", fixed in output)
        assertFalse("synthetic status number must not reach private output", "777" in output)
        assertFalse("service failure details must not reach private output", failureText in output)
        host.stop()
    }
}
