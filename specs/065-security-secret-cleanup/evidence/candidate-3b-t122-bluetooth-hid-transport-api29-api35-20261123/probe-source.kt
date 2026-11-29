package com.chimali.security

import android.content.BroadcastReceiver
import android.content.Context
import android.content.ContextWrapper
import android.content.Intent
import android.content.IntentFilter
import android.os.ParcelFileDescriptor
import android.os.Process
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.events.Fido2EventBus
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapper
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.ctap2.Ctap2GetAssertionHandler
import com.chimali.fido2.ctap2.Ctap2MakeCredentialHandler
import com.chimali.fido2.ctap2.Ctap2ResponseBuilder
import com.chimali.fido2.data.transport.BluetoothHidTransportImpl
import com.chimali.fido2.domain.coordinator.PairedDeviceEventCoordinator
import com.chimali.fido2.domain.exception.Fido2Exception
import com.chimali.fido2.domain.service.AuthenticatorInfoProvider
import com.chimali.fido2.domain.service.UserVerificationService
import io.mockk.mockk
import java.io.File
import java.io.RandomAccessFile
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BluetoothHidTransportConfiguredT122ProbeTest {
    @Test
    fun permissionFailureUsesFixedConfiguredTransportDiagnostic() = runBlocking {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val appContext = instrumentation.targetContext
        val marker = "SEC065_SYNTHETIC_BT_PERMISSION_T122"
        val logFile = appContext.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        var bluetoothLookups = 0
        val syntheticContext =
            object : ContextWrapper(appContext) {
                override fun getSystemService(name: String): Any? {
                    if (name == Context.BLUETOOTH_SERVICE) {
                        bluetoothLookups++
                        throw SecurityException(marker)
                    }
                    return null
                }

                override fun registerReceiver(receiver: BroadcastReceiver?, filter: IntentFilter?): Intent? = null

                override fun registerReceiver(
                    receiver: BroadcastReceiver?,
                    filter: IntentFilter?,
                    flags: Int,
                ): Intent? = null
            }
        val wrapper = BluetoothHidDeviceWrapper(syntheticContext)
        val transport =
            BluetoothHidTransportImpl(
                hidWrapper = wrapper,
                hidReportParser = mockk(relaxed = true),
                makeCredentialHandler = mockk(relaxed = true),
                getAssertionHandler = mockk(relaxed = true),
                responseBuilder = mockk(relaxed = true),
                authenticatorInfoProvider = mockk<AuthenticatorInfoProvider>(relaxed = true),
                fido2EventBus = Fido2EventBus(),
                pairedDeviceEventCoordinator = mockk<PairedDeviceEventCoordinator>(relaxed = true),
                userVerificationService = mockk<UserVerificationService>(relaxed = true),
                masterSeedProvider = mockk<MasterSeedProvider>(relaxed = true),
            )
        val expectedMessages =
            listOf(
                "SecurityException in getProfileProxy - missing BLUETOOTH_CONNECT permission?",
                "Bluetooth HID transport connection failed",
            )
        val beforeLogcat = instrumentation.readProcessLogcat()
        val beforeCounts = expectedMessages.map { message -> beforeLogcat.lineSequence().count { it.contains(message) } }

        val result = transport.connect()

        assertTrue("Transport connection fails for the synthetic permission denial", result.isFailure)
        assertTrue("The wrapper surfaces its permission-denied exception", result.exceptionOrNull() is Fido2Exception.BluetoothPermissionDenied)
        assertEquals("The injected context intercepts the Bluetooth service lookup", 1, bluetoothLookups)
        var appended = logFile.readFrom(start)
        val deadline = System.currentTimeMillis() + 3_000
        while (expectedMessages.any { !appended.contains(it) } && System.currentTimeMillis() < deadline) {
            Thread.sleep(50)
            appended = logFile.readFrom(start)
        }
        expectedMessages.forEach { message -> assertTrue("Private writer contains $message", appended.contains(message)) }
        assertFalse("Private writer omits the injected exception message", appended.contains(marker))

        val logcat = instrumentation.readProcessLogcat()
        expectedMessages.forEachIndexed { index, message ->
            val afterCount = logcat.lineSequence().count { it.contains(message) }
            assertTrue("Logcat contains the fixed message: $message", afterCount > beforeCounts[index])
        }
        assertFalse("Logcat omits the injected exception message", logcat.contains(marker))
    }

    private fun android.app.Instrumentation.readProcessLogcat(): String {
        val descriptor = uiAutomation.executeShellCommand("logcat -d --pid=${Process.myPid()} -v brief")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { file ->
            file.seek(offset)
            ByteArray((file.length() - offset).toInt()).also(file::readFully).decodeToString()
        }
    }
}
