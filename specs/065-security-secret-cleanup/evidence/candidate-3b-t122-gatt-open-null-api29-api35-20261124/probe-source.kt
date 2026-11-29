package com.chimali.fido2.data.transport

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
class AndroidGattHostOpenServerNullT122DeviceTest {
    @Test
    fun missingGattServerUsesFixedConfiguredStartupDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val expectedDetail = "Android did not provide a Bluetooth GATT server"
        val fixed = "AndroidFidoBleGattServerHost: GATT server startup failed"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val context = mockk<Context>()
        val manager = mockk<BluetoothManager>()
        every { context.getSystemService(Context.BLUETOOTH_SERVICE) } returns manager
        every { manager.openGattServer(context, any()) } returns null
        val host = AndroidFidoBleGattServerHost(context, BleSessionOwner())

        val result = host.start({}, { _, _ -> }, { _, _, _ -> }, {})

        assertFalse(result.isSuccess)
        assertTrue(result.exceptionOrNull() is IllegalStateException)
        assertEquals(expectedDetail, result.exceptionOrNull()?.message)
        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed startup warning should reach the configured private writer", fixed in output)
        assertFalse("platform startup detail must not reach private output", expectedDetail in output)
    }
}
