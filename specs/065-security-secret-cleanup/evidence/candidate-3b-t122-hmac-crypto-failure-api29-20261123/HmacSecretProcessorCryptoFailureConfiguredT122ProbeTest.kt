package com.chimali.fido2.data.crypto

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import com.chimali.fido2.Fido2Initializer
import java.io.File
import java.io.RandomAccessFile
import java.security.Security
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class HmacSecretProcessorCryptoFailureConfiguredT122ProbeTest {
    @Test
    fun cryptoFailureDiagnosticContainsNoSyntheticValueInConfiguredDestinations() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        Fido2Initializer.init(context)
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val startingLength = if (logFile.exists()) logFile.length() else 0L
        val originalSeverity = Logger.config.minSeverity
        Logger.setMinSeverity(Severity.Verbose)
        SystemClock.sleep(1500L) // Let initializer-triggered provider warm-up finish.
        val originalProviders = Security.getProviders().toList()
        val rootCopy = ByteArray(32) { 0x39.toByte() }
        val salt = ByteArray(32) { 0x57.toByte() }
        val credentialId = "SEC065_T122_SYNTHETIC_CRYPTO_FAILURE_CREDENTIAL_41A8"
        val processor = HmacSecretProcessor(syntheticMasterSeedProvider(rootCopy))
        try {
            val before = readLogcat(instrumentation)
            originalProviders.forEach { Security.removeProvider(it.name) }
            try {
                assertTrue("all providers should be temporarily isolated", Security.getProviders().isEmpty())
                assertNull(runBlocking { processor.process(credentialId, salt) })
            } finally {
                originalProviders.forEachIndexed { index, provider -> Security.insertProviderAt(provider, index + 1) }
            }

            val pid = Process.myPid().toString()
            val fixedDiagnostic = "hmac-secret processing failed"
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            var fileOutput = logFile.readFrom(startingLength)
            fun processLines(text: String) = text.lineSequence().filter { it.contains(" $pid ") }.toList()
            while ((count(processLines(after), fixedDiagnostic) - count(processLines(before), fixedDiagnostic) < 1 || count(fileOutput.lineSequence().toList(), fixedDiagnostic) < 1) && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
                fileOutput = logFile.readFrom(startingLength)
            }
            val beforeCount = count(processLines(before), fixedDiagnostic)
            val afterLines = processLines(after)
            val fileLines = fileOutput.lineSequence().toList()
            assertEquals("one fixed crypto failure diagnostic should reach Logcat", 1, count(afterLines, fixedDiagnostic) - beforeCount)
            assertEquals("one fixed crypto failure diagnostic should reach the persistent log", 1, count(fileLines, fixedDiagnostic))
            assertFalse("synthetic credential marker must not reach Logcat", afterLines.any { it.contains(credentialId) })
            assertFalse("synthetic credential marker must not reach persistent log", fileLines.any { it.contains(credentialId) })
            assertFalse("synthetic failure details must not reach Logcat", afterLines.any { it.contains("SEC065 synthetic") || it.contains("NoSuchAlgorithmException") })
            assertFalse("synthetic failure details must not reach persistent log", fileLines.any { it.contains("SEC065 synthetic") || it.contains("NoSuchAlgorithmException") })
            assertTrue("processor-owned master-seed copy should be erased", rootCopy.all { it == 0.toByte() })
        } finally {
            rootCopy.fill(0)
            salt.fill(0)
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun syntheticMasterSeedProvider(rootCopy: ByteArray) =
        object : MasterSeedProvider {
            override suspend fun <T> withSessionOwner(
                initialize: Boolean,
                ownerKind: MasterSeedOwnerKind,
                operation: suspend (generation: Long) -> T,
            ): T = operation(1L)

            override fun cancelSessionOwners(ownerKind: MasterSeedOwnerKind) = Unit

            override fun sessionGeneration(): Long = 1L

            override fun isSessionGenerationCurrent(generation: Long): Boolean = true

            override fun clearSession() = Unit

            override suspend fun getMasterSeed(): ByteArray = rootCopy

            override suspend fun getDeviceKeyPair(): HdkKeyPair? = null

            override suspend fun getMnemonic(): CharArray? = null

            override suspend fun importMnemonic(mnemonic: CharArray): ImportMnemonicResult =
                throw UnsupportedOperationException("not used by this probe")
        }

    private fun count(lines: List<String>, marker: String): Int = lines.count { it.contains(marker) }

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
