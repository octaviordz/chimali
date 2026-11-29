package com.chimali.fido2.data.crypto

import co.touchlab.kermit.LogWriter
import co.touchlab.kermit.Logger
import co.touchlab.kermit.Severity
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.security.api.HdkKeyPair
import com.chimali.core.security.api.HdkManager
import com.chimali.core.security.api.MasterSeedProvider
import io.mockk.coEvery
import io.mockk.every
import io.mockk.mockk
import java.security.GeneralSecurityException
import kotlin.test.Test
import kotlin.test.assertEquals
import kotlin.test.assertTrue
import kotlinx.coroutines.test.UnconfinedTestDispatcher
import kotlinx.coroutines.test.runTest
import org.bouncycastle.jce.provider.BouncyCastleProvider
import java.security.Security

class Fido2CryptoServiceT122ProbeTest {
    @Test
    fun providerExceptionsProduceOnlyFixedCryptoFailureMessages() =
        runTest {
            Security.addProvider(BouncyCastleProvider())
            val marker = "SEC065_T122_SYNTHETIC_PROVIDER_DETAIL"
            val previousWriters = Logger.mutableConfig.logWriterList
            val previousSeverity = Logger.mutableConfig.minSeverity
            val records = mutableListOf<Pair<String, Throwable?>>()
            val writer =
                object : LogWriter() {
                    override fun log(
                        severity: Severity,
                        message: String,
                        tag: String,
                        throwable: Throwable?,
                    ) {
                        records += message to throwable
                    }
                }
            try {
                Logger.setMinSeverity(Severity.Verbose)
                Logger.setLogWriters(writer)

                val seedProvider = mockk<MasterSeedProvider>()
                every { seedProvider.sessionGeneration() } returns 1L
                every { seedProvider.isSessionGenerationCurrent(any()) } returns true
                coEvery { seedProvider.getMasterSeed() } answers { ByteArray(32) { (it + 1).toByte() } }
                coEvery { seedProvider.getDeviceKeyPair() } answers {
                    HdkKeyPair(ByteArray(32) { 7 }, ByteArray(65) { 3 })
                }
                val hdkManager = mockk<HdkManager>(relaxed = true)
                every { hdkManager.deriveChild(any(), any(), any()) } throws GeneralSecurityException(marker)
                val service = Fido2CryptoService(hdkManager, seedProvider, PostQuantumCrypto(), UnconfinedTestDispatcher(testScheduler))
                val descriptor =
                    CredentialKeyDescriptor(
                        CredentialId.fromByteArray(ByteArray(16) { it.toByte() }),
                        CredentialKeyDescriptor.COSE_ES256,
                        CredentialKeyDescriptor.P256_PROFILE,
                    )

                assertTrue(service.generateCredentialPublicKey(descriptor) is Outcome.Error)
                assertTrue(service.sign(descriptor, byteArrayOf(1, 2, 3)) is Outcome.Error)
                assertEquals(
                    listOf("Credential public-key derivation failed", "Credential signing failed"),
                    records.map { it.first },
                )
                assertTrue(records.all { (message, throwable) -> marker !in message && throwable == null })
            } finally {
                Logger.setLogWriters(previousWriters)
                Logger.setMinSeverity(previousSeverity)
            }
        }
}
