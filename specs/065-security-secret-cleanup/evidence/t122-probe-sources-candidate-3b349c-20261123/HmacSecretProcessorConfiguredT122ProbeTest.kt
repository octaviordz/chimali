package com.chimali.fido2.data.crypto

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.Fido2Initializer
import io.mockk.coEvery
import io.mockk.mockk
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import java.io.RandomAccessFile
import java.util.Base64

class HmacSecretProcessorConfiguredT122ProbeTest {
    @Test
    fun successfulOutputLengthDiagnosticIsScrubbedAtConfiguredDestinations() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val provider = mockk<MasterSeedProvider>()
        coEvery {
            provider.withSessionOwner(any(), any(), any<suspend (Long) -> ByteArray?>())
        } coAnswers {
            thirdArg<suspend (Long) -> ByteArray?>().invoke(1L)
        }
        val rootCopy = ByteArray(32) { (it + 21).toByte() }
        val rootHex = rootCopy.toHex()
        coEvery { provider.getMasterSeed() } returns rootCopy
        val credentialId = "SEC065_T122_SYNTHETIC_CREDENTIAL_IDENTIFIER"
        val salt = ByteArray(32) { (it + 41).toByte() }
        val saltHex = salt.toHex()
        val saltBase64 = Base64.getEncoder().encodeToString(salt)
        var output: ByteArray? = null
        try {
            val before = readLogcat(instrumentation)
            output = runBlocking { HmacSecretProcessor(provider).process(credentialId, salt) }
            assertTrue("synthetic hmac-secret processing must succeed", output != null && output!!.size == 32)
            assertTrue("test seed copy should be cleared by the caller", rootCopy.all { it == 0.toByte() })
            val actualOutput = requireNotNull(output)
            val outputHex = actualOutput.toHex()
            val outputBase64 = Base64.getEncoder().encodeToString(actualOutput)
            val sourceMessage = "hmac-secret: computed output (32 bytes)"
            val scrubbedMessage = "hmac-secret=[REDACTED]"
            val pid = Process.myPid().toString()
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            var fileOutput = logFile.readFrom(startingLength)
            fun processLines(text: String) = text.lineSequence().filter { it.contains(" $pid ") }.toList()
            while ((processLines(after).none { it.contains(scrubbedMessage) } || !fileOutput.contains(scrubbedMessage)) && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
                fileOutput = logFile.readFrom(startingLength)
            }
            val lines = processLines(after)
            assertTrue("scrubbed diagnostic must reach configured Logcat", lines.any { it.contains(scrubbedMessage) })
            assertFalse("debug HMAC diagnostic must not be persisted by the INFO+ private writer", fileOutput.contains("hmac-secret"))
            assertFalse("raw source diagnostic must be scrubbed before Logcat", lines.any { it.contains(sourceMessage) })
            assertFalse("raw source diagnostic must be scrubbed before private persistence", fileOutput.contains(sourceMessage))
            val markers = listOf(credentialId, rootHex, saltHex, saltBase64, outputHex, outputBase64)
            assertFalse("secret values must not reach Logcat", lines.any { line -> markers.any(line::contains) })
            assertFalse("secret values must not reach private log", markers.any(fileOutput::contains))
            assertFalse("scrubbed output must be newly emitted in Logcat", processLines(before).any { it.contains(scrubbedMessage) })
        } finally {
            output?.fill(0)
            rootCopy.fill(0)
            salt.fill(0)
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun ByteArray.toHex(): String = joinToString("") { "%02x".format(it.toInt() and 0xff) }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { file ->
            file.seek(offset)
            ByteArray((file.length() - offset).toInt()).also(file::readFully).decodeToString()
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1500 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
