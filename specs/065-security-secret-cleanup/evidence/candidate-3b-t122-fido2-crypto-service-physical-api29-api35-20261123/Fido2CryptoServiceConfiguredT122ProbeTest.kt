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
import com.chimali.core.security.api.MasterSeedProvider
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.security.GeneralSecurityException
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test

class Fido2CryptoServiceConfiguredT122ProbeTest {
    @Test
    fun syntheticKeyProviderFailureUsesFixedConfiguredDiagnostic() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val originalSeverity = Logger.config.minSeverity
        Logger.setLogWriters(listOf(LogcatWriter()))
        Logger.setMinSeverity(Severity.Verbose)
        val marker = "SEC065_T122_CRYPTO_PROVIDER_EXCEPTION_MARKER_61D4"
        val seedProvider = mockk<MasterSeedProvider>()
        every { seedProvider.sessionGeneration() } returns 1L
        every { seedProvider.isSessionGenerationCurrent(any()) } returns true
        coEvery { seedProvider.getMasterSeed() } returns ByteArray(32) { 0x41 }
        coEvery { seedProvider.getDeviceKeyPair() } returns HdkKeyPair(ByteArray(32) { 0x42 }, ByteArray(65) { 0x04 })
        val failingManager = object : HdkManager {
            override fun deriveChild(localSecret: ByteArray, parentPublicKey: ByteArray, index: UInt): HdkChild =
                throw GeneralSecurityException(marker)
            override fun deriveChildPrivateKey(parentPrivateKey: ByteArray, factor: ByteArray): ByteArray =
                throw GeneralSecurityException(marker)
        }
        val service = Fido2CryptoService(failingManager, seedProvider, PostQuantumCrypto(), Dispatchers.Unconfined)
        val credentialId = CredentialId.fromByteArray(ByteArray(16) { (it + 1).toByte() })
        val descriptor = CredentialKeyDescriptor(
            credentialId = credentialId,
            coseAlgorithm = CredentialKeyDescriptor.COSE_ES256,
            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
        )
        val expected = "Credential public-key derivation failed"
        val pid = Process.myPid().toString()
        val before = readLogcat(instrumentation)
        try {
            val result = runBlocking { service.generateCredentialPublicKey(descriptor) }
            assertTrue("provider failure should return a sanitized error", result is Outcome.Error<*>)
            val deadline = SystemClock.elapsedRealtime() + 5000L
            var after = readLogcat(instrumentation)
            while (after.lineSequence().none { it.contains(" $pid ") && it.contains(expected) } && SystemClock.elapsedRealtime() < deadline) {
                SystemClock.sleep(50L)
                after = readLogcat(instrumentation)
            }
            val lines = after.lineSequence().filter { it.contains(" $pid ") }.toList()
            assertTrue("fixed operation diagnostic must reach configured Logcat", lines.any { it.contains(expected) })
            assertFalse("provider exception marker must not reach Logcat", lines.any { it.contains(marker) })
            assertFalse("diagnostic must be newly emitted", before.lineSequence().any { it.contains(" $pid ") && it.contains(expected) })
        } finally {
            Logger.setMinSeverity(originalSeverity)
        }
    }

    private fun readLogcat(instrumentation: android.app.Instrumentation): String {
        val descriptor = instrumentation.uiAutomation.executeShellCommand("logcat -d -t 1000 -v threadtime")
        return ParcelFileDescriptor.AutoCloseInputStream(descriptor).bufferedReader().use { it.readText() }
    }
}
