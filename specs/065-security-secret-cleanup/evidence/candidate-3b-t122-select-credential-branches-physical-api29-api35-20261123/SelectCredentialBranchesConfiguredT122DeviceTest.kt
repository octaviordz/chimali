package com.chimali.fido2.domain.usecase

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.model.CredentialSummary
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.domain.model.PasskeyCredential
import kotlinx.coroutines.runBlocking
import kotlinx.datetime.Instant
import org.junit.Assert.assertSame
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class SelectCredentialBranchesConfiguredT122DeviceTest {
    @Test
    fun emptySingleAndMultipleCandidatesHaveExpectedSanitizedDiagnostics() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val rpMarker = "SEC065_T122_SYNTHETIC_RP_BRANCHES_20261123_6DA1"
        val firstIdBytes = ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { 0x31 }
        val secondIdBytes = ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { 0x42 }
        val older = CredentialSummary.fromText(
            id = "branch-old",
            rpId = "https://$rpMarker.invalid",
            credentialId = CredentialId.fromByteArray(firstIdBytes),
            lastUsedAt = Instant.fromEpochMilliseconds(1_000),
            coseAlgorithm = PasskeyCredential.COSE_ES256,
            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
            storedPublicKeyEncoding = byteArrayOf(),
        )
        val newer = CredentialSummary.fromText(
            id = "branch-new",
            rpId = "https://$rpMarker.invalid",
            credentialId = CredentialId.fromByteArray(secondIdBytes),
            lastUsedAt = Instant.fromEpochMilliseconds(2_000),
            coseAlgorithm = PasskeyCredential.COSE_ES256,
            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
            storedPublicKeyEncoding = byteArrayOf(),
        )
        try {
            val useCase = SelectCredentialUseCase()
            assertTrue(useCase(emptyList()) is Outcome.Error)
            assertSame(older, (useCase(listOf(older)) as Outcome.Success).data)
            assertSame(newer, (useCase(listOf(older, newer)) as Outcome.Success).data)
        } finally {
            older.eraseSensitiveText()
            newer.eraseSensitiveText()
            firstIdBytes.fill(0)
            secondIdBytes.fill(0)
        }
    }
}
