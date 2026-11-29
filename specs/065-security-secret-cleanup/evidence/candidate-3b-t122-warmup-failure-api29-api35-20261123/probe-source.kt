package com.chimali.fido2.util.performance

import android.app.Instrumentation
import android.os.ParcelFileDescriptor
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.security.GeneralSecurityException
import java.security.KeyPairGenerator
import java.security.NoSuchAlgorithmException
import java.security.Provider
import java.security.Security
import org.bouncycastle.jce.provider.BouncyCastleProvider
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class WarmUpHelperFailureT122DeviceTest {
    @Test fun generalSecurityFailureEmitsFixedWarningOnly() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_WARMUP_EXCEPTION_DETAIL_20261123"
        val warning = "BouncyCastle warm-up FAILED (non-fatal): operation failure"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val pid = android.os.Process.myPid().toString()
        val before = processLines(readLogcat(instrumentation), pid).count { warning in it }

        Fido2Initializer.init(context)
        awaitLogLine(instrumentation, pid, "BouncyCastle warm-up DONE")

        val provider = Security.getProvider(BouncyCastleProvider.PROVIDER_NAME)
        assertNotNull("initializer must register bundled BC provider", provider)
        val bc = provider!!
        val oldService = bc.getService("KeyPairGenerator", "EC")
        assertNotNull("bundled BC EC key generator must exist before substitution", oldService)
        val serviceMapField = bc.javaClass.getDeclaredField("serviceMap")
        serviceMapField.isAccessible = true
        @Suppress("UNCHECKED_CAST")
        val serviceMap = serviceMapField.get(bc) as MutableMap<String, Provider.Service>
        val serviceKey = serviceMap.entries.firstOrNull { it.value === oldService }?.key
        assertNotNull("BC service map must identify the EC key-generator entry", serviceKey)
        val failingService = Provider.Service(
            bc,
            "KeyPairGenerator",
            "EC",
            marker,
            emptyList(),
            emptyMap<String, String>(),
        )
        try {
            serviceMap[serviceKey!!] = failingService
            assertEquals(marker, bc.getService("KeyPairGenerator", "EC")?.className)
            var directFailure: GeneralSecurityException? = null
            try {
                KeyPairGenerator.getInstance("EC", bc)
            } catch (failure: GeneralSecurityException) {
                directFailure = failure
            }
            assertTrue("synthetic unavailable provider implementation must throw NoSuchAlgorithmException", directFailure is NoSuchAlgorithmException)
            WarmUpHelper.warmUpBouncyCastle()
        } finally {
            serviceMap[serviceKey!!] = oldService!!
        }

        val privateOutput = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed warning should reach configured private writer", warning in privateOutput)
        assertFalse("synthetic provider/exception detail must not reach private writer", marker in privateOutput)
        val processOutput = processLines(readLogcat(instrumentation), pid)
        assertEquals("one failure warning should reach process Logcat", before + 1, processOutput.count { warning in it })
        assertFalse("synthetic provider/exception detail must not reach process Logcat", processOutput.any { marker in it })
    }

    private fun awaitLogLine(instrumentation: Instrumentation, pid: String, expected: String) {
        repeat(40) {
            if (processLines(readLogcat(instrumentation), pid).any { expected in it }) return
            Thread.sleep(250)
        }
        throw AssertionError("configured initialization/warm-up output did not appear")
    }

    private fun readLogcat(instrumentation: Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun processLines(output: String, pid: String): List<String> =
        output.lineSequence().filter { " $pid " in it }.toList()
}
