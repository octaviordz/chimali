package com.chimali.fido2.data.crypto

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.Fido2Initializer
import io.mockk.mockk
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test
import java.io.File
import java.io.RandomAccessFile
import java.util.Base64

class HmacSecretProcessorMalformedInputConfiguredT122ProbeTest {
    @Test
    fun malformedInputsAreScrubbedInLogcatAndPersistedWarningLog() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        val credentialId = "SEC065_T122_SYNTHETIC_CREDENTIAL_ID_77B3"
        val wrongTypeMarker = "SEC065_T122_WRONG_TYPE_MARKER_9C52"
        val unsupportedMarker = "SEC065_T122_UNSUPPORTED_MARKER_A1D4"
        val malformedSalt = ByteArray(33) { (it + 5).toByte() }
        val saltHex = malformedSalt.toHex()
        val saltBase64 = Base64.getEncoder().encodeToString(malformedSalt)
        val processor = HmacSecretProcessor(mockk<MasterSeedProvider>(relaxed = true))
        try {
            val before = readLogcat(instrumentation)
            assertNull(runBlocking { processor.process(credentialId, mapOf("saltEnc" to wrongTypeMarker)) })
            SystemClock.sleep(1200L)
            val unsupported = object { override fun toString() = unsupportedMarker }
            assertNull(runBlocking { processor.process(credentialId, unsupported) })
            SystemClock.sleep(1200L)
            assertNull(runBlocking { processor.process(credentialId, malformedSalt) })

            val pid = Process.myPid().toString()
            val scrubbed = "hmac-secret=[REDACTED]"
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            var fileOutput = logFile.readFrom(startingLength)
            fun processLines(text: String) = text.lineSequence().filter { it.contains(" $pid ") }.toList()
            while ((count(processLines(after), scrubbed) - count(processLines(before), scrubbed) < 3 || count(fileOutput.lineSequence().toList(), scrubbed) < 3) && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
                fileOutput = logFile.readFrom(startingLength)
            }
            val beforeCount = count(processLines(before), scrubbed)
            val afterLines = processLines(after)
            val fileLines = fileOutput.lineSequence().toList()
            assertEquals("three warning messages should be privacy-scrubbed in Logcat", 3, count(afterLines, scrubbed) - beforeCount)
            assertEquals("three warning messages should be privacy-scrubbed in persistent log", 3, count(fileLines, scrubbed))
            val markers = listOf(credentialId, wrongTypeMarker, unsupportedMarker, saltHex, saltBase64)
            assertFalse("synthetic input values must not reach Logcat", afterLines.any { line -> markers.any(line::contains) })
            assertFalse("synthetic input values must not reach persistent log", fileLines.any { line -> markers.any(line::contains) })
            assertFalse("raw warning text must not reach Logcat", afterLines.any { it.contains("saltEnc missing") || it.contains("unsupported extension input") || it.contains("invalid saltEnc") })
            assertFalse("raw warning text must not reach persistent log", fileLines.any { it.contains("saltEnc missing") || it.contains("unsupported extension input") || it.contains("invalid saltEnc") })
        } finally {
            malformedSalt.fill(0)
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun count(lines: List<String>, marker: String): Int = lines.count { it.contains(marker) }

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
