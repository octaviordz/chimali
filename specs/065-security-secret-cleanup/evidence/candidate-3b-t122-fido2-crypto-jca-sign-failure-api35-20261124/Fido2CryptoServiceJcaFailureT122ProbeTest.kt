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
import java.security.PrivateKey
import java.security.Provider
import java.security.Security
import java.security.SignatureException
import java.security.SignatureSpi
import java.security.spec.AlgorithmParameterSpec
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class Fido2CryptoServiceJcaFailureT122ProbeTest {
    @Test
    fun syntheticJcaSignatureFailureEmitsOnlyFixedSigningDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val originalWriters = Logger.mutableConfig.logWriterList
        val originalSeverity = Logger.mutableConfig.minSeverity
        val providerName = "SEC065T122SignatureFailure"
        val oldProvider = Security.getProvider(providerName)
        val marker = "SEC065_T122_JCA_SIGNATURE_EXCEPTION_${System.currentTimeMillis()}"
        val seed = ByteArray(32) { 0x41 }
        val parentPrivate = ByteArray(32) { 0x42 }
        val parentPublic = ByteArray(65) { 0x04 }
        val child = HdkChild(ByteArray(65) { 0x05 }, ByteArray(32) { 0x06 })
        val childPrivate = ByteArray(32).apply { this[lastIndex] = 1 }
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
                override fun deriveChild(localSecret: ByteArray, parentPublicKey: ByteArray, index: UInt): HdkChild = child

                override fun deriveChildPrivateKey(parentPrivateKey: ByteArray, factor: ByteArray): ByteArray =
                    childPrivate
            }
        val service = Fido2CryptoService(manager, seedProvider, PostQuantumCrypto(), Dispatchers.Unconfined)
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
            assertEquals("synthetic provider inserted first", 1, Security.insertProviderAt(SignatureFailureProvider(providerName), 1))
            SignatureFailureSpi.failureMessage = marker
            SignatureFailureSpi.signCalled = false
            Logger.setLogWriters(listOf(LogcatWriter()))
            Logger.setMinSeverity(Severity.Verbose)

            val result = runBlocking { service.sign(descriptor, data) }
            assertTrue("signing returns a sanitized outcome", result is Outcome.Error<*>)
            assertEquals(expected, (result as Outcome.Error).error.message)
            assertTrue("injected JCA Signature.sign implementation was reached", SignatureFailureSpi.signCalled)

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
            assertTrue("derived child private key is erased", childPrivate.all { it == 0.toByte() })
        } finally {
            data.fill(0)
            seed.fill(0)
            parentPrivate.fill(0)
            child.eraseFactor()
            childPrivate.fill(0)
            Security.removeProvider(providerName)
            if (oldProvider != null) Security.insertProviderAt(oldProvider, 1)
            Logger.setLogWriters(originalWriters)
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}

private class SignatureFailureProvider(name: String) : Provider(name, 1.0, "Synthetic T122 signature failure provider") {
    init {
        put("Signature.SHA256withECDSA", SignatureFailureSpi::class.java.name)
    }
}

public class SignatureFailureSpi : SignatureSpi() {
    @Throws(java.security.InvalidKeyException::class)
    override fun engineInitVerify(publicKey: java.security.PublicKey) = Unit

    @Throws(java.security.InvalidKeyException::class)
    override fun engineInitSign(privateKey: PrivateKey) = Unit

    override fun engineUpdate(input: Byte) = Unit

    override fun engineUpdate(input: ByteArray, offset: Int, length: Int) = Unit

    @Throws(SignatureException::class)
    override fun engineSign(): ByteArray {
        signCalled = true
        throw SignatureException(failureMessage)
    }

    override fun engineVerify(signature: ByteArray): Boolean = false

    @Deprecated("Legacy signature parameter API")
    override fun engineSetParameter(name: String, value: Any?) = Unit

    @Deprecated("Legacy signature parameter API")
    override fun engineGetParameter(name: String): Any? = null

    companion object {
        @JvmField var failureMessage: String = ""
        @JvmField var signCalled: Boolean = false
    }
}
