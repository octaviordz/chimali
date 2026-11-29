package com.chimali.fido2.bluetooth

import android.bluetooth.BluetoothDevice
import android.bluetooth.BluetoothHidDevice
import android.content.Context
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import io.mockk.every
import io.mockk.mockk
import java.io.File
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidDeviceWrapperConnectBranchesConfiguredT122DeviceTest {
    @Test
    fun pairedDeviceConnectFailureBranchesUseFixedConfiguredDiagnostics() {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val wrapperContext = mockk<Context>(relaxed = true)

        val missingProxy = BluetoothHidDeviceWrapper(wrapperContext)
        val missingProxyDevice = mockk<BluetoothDevice>(relaxed = true)
        assertFalse(missingProxy.connect(missingProxyDevice))

        val unbonded = mockk<BluetoothDevice>()
        every { unbonded.bondState } returns BluetoothDevice.BOND_NONE
        val unbondedWrapper = BluetoothHidDeviceWrapper(wrapperContext)
        setPrivateField(unbondedWrapper, "hidDevice", mockk<BluetoothHidDevice>(relaxed = true))
        assertFalse(unbondedWrapper.connect(unbonded))

        val permissionMarker = "SEC065_T122_CONNECT_PERMISSION_DETAIL_20261123"
        val permissionDevice = mockk<BluetoothDevice>()
        every { permissionDevice.bondState } returns BluetoothDevice.BOND_BONDED
        val permissionHid = mockk<BluetoothHidDevice>()
        every { permissionHid.connect(permissionDevice) } throws SecurityException(permissionMarker)
        val permissionWrapper = BluetoothHidDeviceWrapper(wrapperContext)
        setPrivateField(permissionWrapper, "hidDevice", permissionHid)
        assertFalse(permissionWrapper.connect(permissionDevice))

        val stateMarker = "SEC065_T122_CONNECT_STATE_DETAIL_20261123"
        val stateDevice = mockk<BluetoothDevice>()
        every { stateDevice.bondState } returns BluetoothDevice.BOND_BONDED
        val stateHid = mockk<BluetoothHidDevice>()
        every { stateHid.connect(stateDevice) } throws IllegalStateException(stateMarker)
        val stateWrapper = BluetoothHidDeviceWrapper(wrapperContext)
        setPrivateField(stateWrapper, "hidDevice", stateHid)
        assertFalse(stateWrapper.connect(stateDevice))

        val output = logFile.readText().drop(oldLength.toInt())
        assertTrue("permission failure should have a fixed private diagnostic", "connect: Bluetooth permission denied for paired device" in output)
        assertTrue("availability failure should have a fixed private diagnostic", "connect: Bluetooth not available for paired device — operation failure" in output)
        assertFalse("permission exception detail must be omitted", permissionMarker in output)
        assertFalse("state exception detail must be omitted", stateMarker in output)
    }

    private fun setPrivateField(instance: Any, name: String, value: Any) {
        instance.javaClass.getDeclaredField(name).apply { isAccessible = true; set(instance, value) }
    }
}
