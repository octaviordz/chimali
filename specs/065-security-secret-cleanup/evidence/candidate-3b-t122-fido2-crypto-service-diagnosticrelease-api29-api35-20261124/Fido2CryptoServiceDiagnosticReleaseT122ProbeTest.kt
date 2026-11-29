package com.chimali.fido2.data.crypto

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import android.util.Log
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.security.api.HdkChild
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.HdkManager
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import java.io.File
import java.io.RandomAccessFile
import java.security.GeneralSecurityException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class Fido2CryptoServiceDiagnosticReleaseT122ProbeTest {
    @Test
    fun syntheticSigningFailureUsesConfiguredReleasePrivateWriterOnly() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val context = instrumentation.targetContext
        val marker = "SEC065_T122_DIAGNOSTIC_RELEASE_SIGN_FAILURE_${System.currentTimeMillis()}"
        val expected = "Credential signing failed"
        val runId = "SEC065_T122_DIAGREL_SIGN_${System.currentTimeMillis()}"
        val begin = "$runId-BEGIN"
        val end = "$runId-END"
        val logFile = context.filesDir.resolve("logs/fido2_crash_log.txt")
        val start = if (logFile.exists()) logFile.length() else 0L
        val pid = Process.myPid()
        val seed = ByteArray(32) { 0x41 }
        val parentPrivate = ByteArray(32) { 0x42 }
        val parentPublic = ByteArray(65) { 0x04 }
        val data = marker.encodeToByteArray()
        val seedProvider =
            object : MasterSeedProvider {
                override suspend fun <T> withSessionOwner(
                    initialize: Boolean,
                    ownerKind: MasterSeedOwnerKind,
                    operation: suspend (generation: Long) -> T,
                ): T = operation(sessionGeneration())

                override fun cancelSessionOwners(ownerKind: MasterSeedOwnerKind) = Unit

                override fun sessionGeneration(): Long = 1L

                override fun isSessionGenerationCurrent(generation: Long): Boolean = generation == 1L

                override fun clearSession() = Unit

                override suspend fun getMasterSeed(): ByteArray = seed

                override suspend fun getDeviceKeyPair(): HdkKeyPair = HdkKeyPair(parentPrivate, parentPublic)

                override suspend fun getMnemonic(): CharArray? = null

                override suspend fun importMnemonic(mnemonic: CharArray): ImportMnemonicResult =
                    error("This probe does not import wallet material")
            }
        val manager =
            object : HdkManager {
                override fun deriveChild(localSecret: ByteArray, parentPublicKey: ByteArray, index: UInt): HdkChild =
                    throw GeneralSecurityException(marker)

                override fun deriveChildPrivateKey(parentPrivateKey: ByteArray, factor: ByteArray): ByteArray =
                    error("The failing deriveChild call should stop signing first")
            }
        val service = Fido2CryptoService(manager, seedProvider, PostQuantumCrypto(), Dispatchers.Unconfined)
        val descriptor =
            CredentialKeyDescriptor(
                credentialId = CredentialId.fromByteArray(ByteArray(16) { (it + 1).toByte() }),
                coseAlgorithm = CredentialKeyDescriptor.COSE_ES256,
                derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
            )
        try {
            Log.i(TEST_TAG, begin)
            val result = runBlocking { service.sign(descriptor, data) }
            Log.i(TEST_TAG, end)
            assertTrue("release signing failure returns a sanitized outcome", result is Outcome.Error<*>)
            assertEquals(expected, (result as Outcome.Error).error.message)

            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var appended = logFile.readFrom(start)
            while (!appended.contains(expected) && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                appended = logFile.readFrom(start)
            }
            assertTrue("fixed diagnostic reaches the configured private crash file", appended.contains(expected))
            assertFalse("private diagnostic omits the provider exception and signing input marker", appended.contains(marker))

            val processLogcat = readProcessLogcat(instrumentation, pid)
            val beginIndex = processLogcat.lastIndexOf(begin)
            val endIndex = processLogcat.indexOf(end, beginIndex + begin.length)
            assertTrue("release probe Logcat contains its start marker", beginIndex >= 0)
            assertTrue("release probe Logcat contains its end marker", endIndex > beginIndex)
            val emitted = processLogcat.substring(beginIndex + begin.length, endIndex)
            assertFalse("release diagnostic is private-file only", emitted.contains(expected))
            assertFalse("process Logcat omits the provider exception and signing input marker", emitted.contains(marker))
            assertTrue("operation-owned seed is erased", seed.all { it == 0.toByte() })
            assertTrue("operation-owned parent private key is erased", parentPrivate.all { it == 0.toByte() })
            assertTrue("isolated non-debuggable release package", context.packageName == "com.chimali.diagnosticrelease")
        } finally {
            data.fill(0)
            seed.fill(0)
            parentPrivate.fill(0)
        }
    }

    private fun File.readFrom(offset: Long): String {
        if (!exists() || length() <= offset) return ""
        return RandomAccessFile(this, "r").use { file ->
            file.seek(offset)
            ByteArray((file.length() - offset).toInt()).also(file::readFully).decodeToString()
        }
    }

    private fun readProcessLogcat(
        instrumentation: android.app.Instrumentation,
        pid: Int,
    ): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 --pid $pid -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }

    private companion object {
        const val TEST_TAG = "SEC065-T122-DiagnosticRelease"
    }
}
