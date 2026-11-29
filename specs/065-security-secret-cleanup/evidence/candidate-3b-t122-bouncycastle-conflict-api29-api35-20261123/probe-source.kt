package com.chimali.fido2.util.crypto

import android.app.Instrumentation
import android.os.ParcelFileDescriptor
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.security.Provider
import java.security.Security
import org.bouncycastle.jce.provider.BouncyCastleProvider
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class BouncyCastleLoaderConflictT122DeviceTest {
    @Test fun conflictingProviderIsReplacedWithFixedDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_CONFLICTING_BC_PROVIDER_DETAIL_20261123"
        val message = "Registering bundled BouncyCastle provider (replacing existing: true)"
        val logFile = File(context.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val pid = android.os.Process.myPid().toString()

        Fido2Initializer.init(context)
        awaitLogLine(instrumentation, pid, "BouncyCastle warm-up DONE")
        val originalProvider = Security.getProvider(BouncyCastleProvider.PROVIDER_NAME)
        assertNotNull("initializer must register the original bundled provider", originalProvider)
        val before = processLines(readLogcat(instrumentation), pid).count { message in it }
        try {
            Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
            Security.insertProviderAt(ConflictingBcProvider(marker), 1)
            val replacement = BouncyCastleLoader.ensureRegistered()
            assertTrue("loader must return the bundled BC implementation", replacement is BouncyCastleProvider)
            assertSame("registered provider must be the returned bundled implementation", replacement, Security.getProvider(BouncyCastleProvider.PROVIDER_NAME))
        } finally {
            Security.removeProvider(BouncyCastleProvider.PROVIDER_NAME)
            originalProvider?.let { Security.insertProviderAt(it, 1) }
        }

        assertSame("test must restore the original provider", originalProvider, Security.getProvider(BouncyCastleProvider.PROVIDER_NAME))
        val privateOutput = logFile.readText().drop(oldLength.toInt())
        assertTrue("fixed replacement diagnostic should reach configured private writer", message in privateOutput)
        assertFalse("synthetic provider detail must not reach private writer", marker in privateOutput)
        val processOutput = processLines(readLogcat(instrumentation), pid)
        assertEquals("one fixed replacement diagnostic should reach process Logcat", before + 1, processOutput.count { message in it })
        assertFalse("synthetic provider detail must not reach process Logcat", processOutput.any { marker in it })
    }

    private fun awaitLogLine(instrumentation: Instrumentation, pid: String, expected: String) {
        repeat(40) {
            if (processLines(readLogcat(instrumentation), pid).any { expected in it }) return
            Thread.sleep(250)
        }
        throw AssertionError("FIDO2 initialization/warm-up output did not appear")
    }

    private fun readLogcat(instrumentation: Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -v threadtime -t 3000")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private fun processLines(output: String, pid: String): List<String> =
        output.lineSequence().filter { " $pid " in it }.toList()

    private class ConflictingBcProvider(marker: String) : Provider("BC", 1.0, marker)
}
