package com.chimali.fido2.domain.usecase

import com.chimali.core.common.annotation.Req
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.model.CredentialSummary
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.data.crypto.AssertionExtensionOutputProvider
import com.chimali.fido2.data.crypto.ClientDataHashService
import com.chimali.fido2.data.crypto.Fido2CryptoService
import com.chimali.fido2.domain.model.GetAssertionOptions
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.model.UserVerificationRequirement
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.domain.service.BiometricStrength
import com.chimali.fido2.domain.service.BiometricType
import com.chimali.fido2.domain.service.UserVerificationAvailability
import com.chimali.fido2.domain.service.UserVerificationService
import com.chimali.fido2.testing.testCredentialIdFromLabel
import io.mockk.coEvery
import io.mockk.coVerify
import io.mockk.mockk
import java.security.KeyPairGenerator
import java.security.Signature
import kotlin.test.BeforeTest
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertIs
import kotlin.test.assertTrue
import kotlinx.coroutines.test.runTest

/** Focused assertion-data signature and exceptional-cleanup tests. */
@Req("NFR-SEC-041", "TR-AUTH-031")
class GetAssertionSignedAuthenticatorDataTest {
    private val rpId = RpId("https://example.com")
    private lateinit var credentialRepository: CredentialRepository
    private lateinit var userVerificationService: UserVerificationService
    private lateinit var selectCredentialUseCase: SelectCredentialUseCase
    private lateinit var cryptoService: Fido2CryptoService
    private lateinit var extensionOutputProvider: AssertionExtensionOutputProvider
    private lateinit var useCase: GetAssertionUseCase

    @BeforeTest
    fun setup() {
        credentialRepository = mockk()
        userVerificationService = mockk()
        selectCredentialUseCase = mockk()
        cryptoService = mockk()
        extensionOutputProvider = mockk()

        coEvery { userVerificationService.getUserVerificationAvailability() } returns
            UserVerificationAvailability(
                isBiometricAvailable = true,
                isPinAvailable = true,
                isDeviceLockAvailable = false,
                supportedBiometricTypes = listOf(BiometricType.FINGERPRINT),
                maxPinLength = 8,
                minPinLength = 4,
                biometricStrength = BiometricStrength.STRONG,
            )

        useCase =
            GetAssertionUseCase(
                credentialRepository,
                userVerificationService,
                selectCredentialUseCase,
                cryptoService,
                ClientDataHashService(),
                extensionOutputProvider,
            )
    }

    @Test
    fun `signature covers returned authenticator data including extension bytes`() =
        runTest {
            val summary = createSummary("signed-extension")
            val extensionCbor =
                byteArrayOf(
                    0xA1.toByte(),
                    0x6B,
                    0x68,
                    0x6D,
                    0x61,
                    0x63,
                    0x2D,
                    0x73,
                    0x65,
                    0x63,
                    0x72,
                    0x65,
                    0x74,
                    0x41,
                    0x01,
                )
            val extensionExpected = extensionCbor.copyOf()
            val clientDataHash = ByteArray(32) { it.toByte() }
            val options =
                GetAssertionOptions.create(
                    rpId = rpId,
                    clientDataHash = clientDataHash,
                    userVerification = UserVerificationRequirement.DISCOURAGED,
                    extensions = mapOf("hmac-secret" to mapOf(1 to ByteArray(32) { 0x44 })),
                )
            val pair =
                KeyPairGenerator
                    .getInstance("EC")
                    .apply { initialize(256) }
                    .generateKeyPair()
            coEvery {
                credentialRepository.getCredentialSummariesForRpText(match { it.contentEquals(rpId.value) })
            } returns Outcome.Success(listOf(summary))
            coEvery { selectCredentialUseCase(any()) } returns Outcome.Success(summary)
            coEvery { credentialRepository.getSignCount(summary.credentialId) } returns Outcome.Success(0L)
            coEvery { credentialRepository.updateSignCount(summary.credentialId, 1L) } returns Outcome.Success(Unit)
            coEvery { extensionOutputProvider.encode(options, summary.credentialId) } returns extensionCbor
            coEvery { cryptoService.sign(any(), any(), any()) } coAnswers {
                val signer = Signature.getInstance("SHA256withECDSA")
                signer.initSign(pair.private)
                signer.update(secondArg<ByteArray>())
                Outcome.Success(signer.sign())
            }

            val assertion =
                assertIs<Outcome.Success<com.chimali.fido2.domain.model.AssertionObject>>(
                    useCase(options),
                ).data
            assertTrue(assertion.authData[32].toInt() and 0x80 != 0)
            assertContentEquals(extensionExpected, assertion.authData.copyOfRange(37, assertion.authData.size))
            val signed = assertion.authData + options.clientDataHash
            val verifier = Signature.getInstance("SHA256withECDSA")
            verifier.initVerify(pair.public)
            verifier.update(signed)
            assertTrue(verifier.verify(assertion.signature))
            signed[32] = (signed[32].toInt() xor 0x80).toByte()
            verifier.initVerify(pair.public)
            verifier.update(signed)
            assertTrue(!verifier.verify(assertion.signature))
            assertion.authData.fill(0)
            assertion.signature.fill(0)
            extensionExpected.fill(0)
            options.eraseSensitiveText()
        }

    @Test
    fun `unsupported hmac-secret request signs an assertion without extension output`() =
        runTest {
            val summary = createSummary("unsupported-hmac-secret")
            val clientDataHash = ByteArray(32) { (it + 3).toByte() }
            val salt = ByteArray(32) { 0x5A }
            val options =
                GetAssertionOptions.create(
                    rpId = rpId,
                    clientDataHash = clientDataHash,
                    userVerification = UserVerificationRequirement.DISCOURAGED,
                    extensions = mapOf("hmac-secret" to mapOf(1 to salt)),
                )
            val pair =
                KeyPairGenerator
                    .getInstance("EC")
                    .apply { initialize(256) }
                    .generateKeyPair()
            extensionOutputProvider = AssertionExtensionOutputProvider()
            useCase =
                GetAssertionUseCase(
                    credentialRepository,
                    userVerificationService,
                    selectCredentialUseCase,
                    cryptoService,
                    ClientDataHashService(),
                    extensionOutputProvider,
                )
            coEvery {
                credentialRepository.getCredentialSummariesForRpText(match { it.contentEquals(rpId.value) })
            } returns Outcome.Success(listOf(summary))
            coEvery { selectCredentialUseCase(any()) } returns Outcome.Success(summary)
            coEvery { credentialRepository.getSignCount(summary.credentialId) } returns Outcome.Success(6L)
            coEvery { credentialRepository.updateSignCount(summary.credentialId, 7L) } returns Outcome.Success(Unit)
            coEvery { cryptoService.sign(any(), any(), any()) } coAnswers {
                val signer = Signature.getInstance("SHA256withECDSA")
                signer.initSign(pair.private)
                signer.update(secondArg<ByteArray>())
                Outcome.Success(signer.sign())
            }

            var assertion: com.chimali.fido2.domain.model.AssertionObject? = null
            var signed: ByteArray? = null
            try {
                assertion =
                    assertIs<Outcome.Success<com.chimali.fido2.domain.model.AssertionObject>>(
                        useCase(options),
                    ).data
                val result = requireNotNull(assertion)
                assertEquals(37, result.authData.size)
                assertEquals(0, result.authData[32].toInt() and 0x80)
                val signCount =
                    result.authData
                        .sliceArray(33..36)
                        .fold(0L) { value, byte -> (value shl 8) or (byte.toLong() and 0xFF) }
                assertEquals(7L, signCount)

                val signingInput = result.authData + clientDataHash
                signed = signingInput
                val verifier = Signature.getInstance("SHA256withECDSA")
                verifier.initVerify(pair.public)
                verifier.update(signingInput)
                assertTrue(verifier.verify(result.signature))

                signingInput[32] = (signingInput[32].toInt() xor 0x80).toByte()
                verifier.initVerify(pair.public)
                verifier.update(signingInput)
                assertTrue(!verifier.verify(result.signature))
            } finally {
                assertion?.authData?.fill(0)
                assertion?.signature?.fill(0)
                signed?.fill(0)
                salt.fill(0)
                clientDataHash.fill(0)
                options.eraseSensitiveText()
            }
        }

    @Test
    fun `base authenticator data is erased when extension encoding throws`() =
        runTest {
            val summary = createSummary("extension-encoding-failure")
            val options =
                GetAssertionOptions.create(
                    rpId = rpId,
                    clientDataHash = ByteArray(32) { it.toByte() },
                    userVerification = UserVerificationRequirement.DISCOURAGED,
                    extensions = mapOf("hmac-secret" to mapOf(1 to ByteArray(32) { 0x44 })),
                )
            var observedBaseAuthData: ByteArray? = null
            useCase.onBaseAuthDataCreatedForTest = { observedBaseAuthData = it }
            coEvery {
                credentialRepository.getCredentialSummariesForRpText(match { it.contentEquals(rpId.value) })
            } returns Outcome.Success(listOf(summary))
            coEvery { selectCredentialUseCase(any()) } returns Outcome.Success(summary)
            coEvery { credentialRepository.getSignCount(summary.credentialId) } returns Outcome.Success(0L)
            coEvery { extensionOutputProvider.encode(options, summary.credentialId) } throws
                IllegalStateException("synthetic extension failure")

            assertFailsWith<IllegalStateException> { useCase(options) }

            val baseAuthData = requireNotNull(observedBaseAuthData)
            assertContentEquals(ByteArray(baseAuthData.size), baseAuthData)
            coVerify(exactly = 0) { cryptoService.sign(any(), any(), any()) }
            coVerify(exactly = 0) { credentialRepository.updateSignCount(summary.credentialId, any()) }
            options.eraseSensitiveText()
        }

    private fun createSummary(id: String): CredentialSummary {
        val credentialId: CredentialId = testCredentialIdFromLabel(id)
        return CredentialSummary.fromRpId(
            id = id,
            rpId = rpId,
            credentialId = credentialId,
            lastUsedAt = TimeProvider().now(),
            coseAlgorithm = PasskeyCredential.COSE_ES256,
            derivationProfile = CredentialKeyDescriptor.profileFor(PasskeyCredential.COSE_ES256),
            storedPublicKeyEncoding = byteArrayOf(),
        )
    }
}
