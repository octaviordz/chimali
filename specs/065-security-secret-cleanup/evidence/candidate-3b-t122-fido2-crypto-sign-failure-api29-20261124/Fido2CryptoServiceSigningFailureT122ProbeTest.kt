package com.chimali.fido2.data.crypto

import android.os.ParcelFileDescriptor
import android.os.Process
import android.os.SystemClock
import androidx.test.platform.app.InstrumentationRegistry
import co.touchlab.kermit.LogcatWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.security.api.HdkChild
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.HdkManager
import com.chimali.core.security.api.ImportMnemonicResult
import com.chimali.core.security.api.MasterSeedOwnerKind
import com.chimali.core.security.api.MasterSeedProvider
import java.security.GeneralSecurityException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class Fido2CryptoServiceSigningFailureT122ProbeTest {
    @Test
    fun syntheticSignerFailureEmitsOnlyFixedSigningDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val priorWriters = Logger.mutableConfig.logWriterList
        val priorSeverity = Logger.mutableConfig.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)

        val marker = "SEC065_T122_CRYPTO_SIGNER_FAILURE_${System.currentTimeMillis()}"
        val seed = ByteArray(32) { 0x41 }
        val parentPrivate = ByteArray(32) { 0x42 }
        val parentPublic = ByteArray(65) { 0x04 }
        val child = HdkChild(ByteArray(65) { 0x05 }, ByteArray(32) { 0x06 })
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
        val failingManager =
            object : HdkManager {
                override fun deriveChild(localSecret: ByteArray, parentPublicKey: ByteArray, index: UInt): HdkChild = child

                override fun deriveChildPrivateKey(parentPrivateKey: ByteArray, factor: ByteArray): ByteArray =
                    throw GeneralSecurityException(marker)
            }
        val service = Fido2CryptoService(failingManager, seedProvider, PostQuantumCrypto(), Dispatchers.Unconfined)
        val descriptor =
            CredentialKeyDescriptor(
                credentialId = CredentialId.fromByteArray(ByteArray(16) { (it + 1).toByte() }),
                coseAlgorithm = CredentialKeyDescriptor.COSE_ES256,
                derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
            )
        val expected = "Credential signing failed"
        val pid = Process.myPid().toString()
        val before = readLogcat(instrumentation)
        try {
            val result = runBlocking { service.sign(descriptor, data) }
            assertTrue("signing failure returns a sanitized outcome", result is Outcome.Error<*>)
            assertEquals(expected, (result as Outcome.Error).error.message)

            val deadline = SystemClock.elapsedRealtime() + 5_000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val processLines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed signing diagnostic reaches process Logcat", processLines.any { it.contains(expected) })
            assertFalse("provider exception and signed-data markers are absent", processLines.any { it.contains(marker) })
            assertFalse("fixed diagnostic is newly emitted", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
            assertTrue("operation-owned seed is erased", seed.all { it == 0.toByte() })
            assertTrue("operation-owned parent private key is erased", parentPrivate.all { it == 0.toByte() })
            assertTrue("operation-owned child factor is erased", child.factor.all { it == 0.toByte() })
        } finally {
            data.fill(0)
            seed.fill(0)
            parentPrivate.fill(0)
            child.eraseFactor()
            Logger.setLogWriters(priorWriters)
            Logger.setMinSeverity(priorSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
