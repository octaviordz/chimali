package com.chimali.fido2.domain.usecase

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import com.chimali.core.domain.model.CredentialSummary
import com.chimali.core.domain.model.CredentialKeyDescriptor
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.fido2.Fido2Initializer
import com.chimali.fido2.domain.model.PasskeyCredential
import kotlinx.coroutines.runBlocking
import kotlinx.datetime.Instant
import org.junit.Assert.assertSame
import org.junit.Test
import org.junit.runner.RunWith

@RunWith(AndroidJUnit4::class)
class SelectCredentialConfiguredT122DeviceTest {
    @Test
    fun multipleCandidateDiagnosticsOmitSyntheticRpAssociation() = runBlocking {
        val context = InstrumentationRegistry.getInstrumentation().targetContext
        Fido2Initializer.init(context)
        val rpMarker = "SEC065_T122_SYNTHETIC_RP_20261123_C842"
        val firstIdBytes = ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { 0x11 }
        val secondIdBytes = ByteArray(CredentialId.MIN_CREDENTIAL_ID_BYTES) { 0x22 }
        val older = CredentialSummary.fromText(
            id = "synthetic-old",
            rpId = "https://$rpMarker.invalid",
            credentialId = CredentialId.fromByteArray(firstIdBytes),
            lastUsedAt = Instant.fromEpochMilliseconds(1_000),
            coseAlgorithm = PasskeyCredential.COSE_ES256,
            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
            storedPublicKeyEncoding = byteArrayOf(),
        )
        val newer = CredentialSummary.fromText(
            id = "synthetic-new",
            rpId = "https://$rpMarker.invalid",
            credentialId = CredentialId.fromByteArray(secondIdBytes),
            lastUsedAt = Instant.fromEpochMilliseconds(2_000),
            coseAlgorithm = PasskeyCredential.COSE_ES256,
            derivationProfile = CredentialKeyDescriptor.P256_PROFILE,
            storedPublicKeyEncoding = byteArrayOf(),
        )
        try {
            val selected = SelectCredentialUseCase()(listOf(older, newer))
            assertSame(newer, (selected as com.chimali.core.common.result.Outcome.Success).data)
        } finally {
            older.eraseSensitiveText()
            newer.eraseSensitiveText()
            firstIdBytes.fill(0)
            secondIdBytes.fill(0)
        }
    }
}
