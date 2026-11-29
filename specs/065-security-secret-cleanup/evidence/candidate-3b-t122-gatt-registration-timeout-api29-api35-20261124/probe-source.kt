package com.chimali.fido2.data.transport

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
import java.util.concurrent.TimeoutException
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class AndroidGattHostServiceRegistrationTimeoutT122DeviceTest {
    @Test
    fun missingServiceAddedCallbackUsesFixedConfiguredDiagnostic() = runBlocking {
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
        every { server.addService(capture(service)) } returns true
        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())

        val result = host.start({}, { _, _ -> }, { _, _, _ -> }, {})

        assertFalse(result.isSuccess)
        val failure = result.exceptionOrNull()
        assertTrue("missing callback should return TimeoutException", failure is TimeoutException)
        val detail = failure?.message.orEmpty()
        assertTrue("caller should receive timeout context", detail.contains(service.captured.uuid.toString()))
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed startup warning should reach the configured private writer", fixed in output)
        assertFalse("service UUID and timeout details must not reach private output", detail in output)
    }
}
