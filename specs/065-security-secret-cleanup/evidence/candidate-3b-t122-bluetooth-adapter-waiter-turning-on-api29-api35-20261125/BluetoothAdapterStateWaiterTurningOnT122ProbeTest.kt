package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothAdapter
import androidx.test.ext.junit.runners.AndroidJUnit4
import co.touchlab.kermit.LogWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import io.mockk.every
import io.mockk.mockk
import io.mockk.verify
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothAdapterStateWaiterTurningOnT122ProbeTest {
    @Test
    fun turningOnRetriesLogOnlyBoundedFixedFieldsAndReturnFinalState() = runBlocking {
        val adapter = mockk<BluetoothAdapter>()
        every { adapter.state } returnsMany
            listOf(
                BluetoothAdapter.STATE_TURNING_ON,
                BluetoothAdapter.STATE_TURNING_ON,
                BluetoothAdapter.STATE_ON,
            )
        val events = mutableListOf<Pair<Severity, String>>()
        val writer = object : LogWriter() {
            override fun log(severity: Severity, message: String, tag: String, throwable: Throwable?) {
                events += severity to message
                assertEquals(null, throwable)
            }
        }
        val previousWriters = Logger.mutableConfig.logWriterList
        try {
            Logger.setLogWriters(writer)

            val result = BluetoothAdapterStateWaiter { adapter }.waitForBluetoothToTurnOn()

            assertEquals(BluetoothAdapter.STATE_ON, result)
            verify(exactly = 3) { adapter.state }
            assertEquals(2, events.size)
            assertTrue(events.all { it.first == Severity.Debug })
            assertTrue(events[0].second.contains("attempt 1"))
            assertTrue(events[1].second.contains("attempt 2"))
            assertTrue(events.all { it.second.contains("500ms") })
        } finally {
            Logger.setLogWriters(previousWriters)
        }
    }
}
