package com.chimali.fido2.data.transport

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BleSessionOwnerConfiguredT122DeviceTest {
    @Test
    fun secondHostRejectionUsesFixedConfiguredDiagnostic() {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val markerA = "02:00:00:00:65:01"
        val markerB = "02:00:00:00:65:02"
        val fixed = "BleSessionOwner: Rejected second host while a session is active"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val owner = BleSessionOwner()

        assertTrue(owner.connectHost(markerA))
        assertFalse(owner.connectHost(markerB))
        assertEquals(markerA, owner.activeDeviceAddress)

        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed host-rejection diagnostic should reach private writer", fixed in output)
        assertFalse("synthetic peer addresses must not reach private writer", markerA in output || markerB in output)
    }
}
