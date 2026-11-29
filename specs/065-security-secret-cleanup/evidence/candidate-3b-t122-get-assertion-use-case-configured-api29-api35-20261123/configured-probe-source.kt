package com.chimali.fido2.domain.usecase

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.model.CredentialSummary
import com.chimali.core.domain.time.TimeProvider
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.data.crypto.ClientDataHashService
import com.chimali.fido2.data.crypto.Fido2CryptoService
import com.chimali.fido2.domain.model.GetAssertionOptions
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.model.UserVerificationRequirement
import com.chimali.fido2.domain.repository.CredentialRepository
import com.chimali.fido2.domain.service.UserVerificationAvailability
import com.chimali.fido2.domain.service.UserVerificationService
import io.mockk.coEvery
import io.mockk.mockk
import java.io.File
import kotlinx.coroutines.runBlocking
import org.junit.Assert.assertFalse
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class GetAssertionUseCaseConfiguredT122DeviceTest {
    @Test
    fun counterPersistenceFailureUsesFixedConfiguredDiagnostic() = runBlocking {
        val appContext = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(appContext)

        val marker = "SEC065_T122_ASSERTION_COUNTER_WRITE_DETAIL_20261123"
        val fixed = "Failed to persist assertion sign count"
        val logFile = File(appContext.filesDir, "logs/fido2_crash_log.txt")
        val oldLength = if (logFile.isFile) logFile.length() else 0L
        val rpId = RpId("https://$marker.example.com")
        val options =
            GetAssertionOptions.create(
                rpId = rpId,
                clientDataHash = ByteArray(32) { it.toByte() },
                userVerification = UserVerificationRequirement.DISCOURAGED,
            )
        val credentialId = CredentialId.fromByteArray(ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { (it + 1).toByte() })
        val summary =
            CredentialSummary.fromRpId(
                id = marker,
                rpId = rpId,
                credentialId = credentialId,
                lastUsedAt = TimeProvider().now(),
                coseAlgorithm = PasskeyCredential.COSE_ES256,
                derivationProfile = CredentialKeyDescriptor.profileFor(PasskeyCredential.COSE_ES256),
                storedPublicKeyEncoding = byteArrayOf(),
            )
        val repository = mockk<CredentialRepository>()
        val userVerification = mockk<UserVerificationService>()
        val selector = mockk<SelectCredentialUseCase>()
        val crypto = mockk<Fido2CryptoService>()
        coEvery { userVerification.getUserVerificationAvailability() } returns mockk<UserVerificationAvailability>(relaxed = true)
        coEvery { repository.getCredentialSummariesForRpText(any()) } returns Outcome.Success(listOf(summary))
        coEvery { selector(any()) } returns Outcome.Success(summary)
        coEvery { repository.getSignCount(credentialId) } returns Outcome.Success(10L)
        coEvery { crypto.sign(any(), any(), any()) } returns Outcome.Success(ByteArray(72) { 0x30.toByte() })
        coEvery { repository.updateSignCount(credentialId, 11L) } returns
            Outcome.Error(DomainError.DatabaseError(marker, IllegalStateException(marker)))
        val useCase =
            GetAssertionUseCase(
                credentialRepository = repository,
                userVerificationService = userVerification,
                selectCredentialUseCase = selector,
                cryptoService = crypto,
                clientDataHashService = ClientDataHashService(),
            )

        val result = useCase(options)
        assertTrue("counter persistence failure should be returned", result is Outcome.Error<*>)
        val error = (result as Outcome.Error<*>).error
        assertTrue("counter persistence error type should be preserved", error is DomainError.DatabaseError)
        assertTrue("fixed counter diagnostic should reach private writer", fixed in logFile.readText().drop(oldLength.toInt()))
        assertFalse("RP/account and persistence exception detail must not reach private writer", marker in logFile.readText().drop(oldLength.toInt()))
        assertTrue("returned error must be sanitized", error.message.orEmpty().contains("Unable to persist credential signing counter"))
        assertFalse("returned error must omit the synthetic marker", error.message.orEmpty().contains(marker))
        assertFalse("returned cause must omit the synthetic marker", error.cause?.stackTraceToString()?.contains(marker) == true)
    }
}
