package com.chimali.fido2.testing

import com.chimali.core.common.annotation.Req
import com.chimali.core.domain.valueobject.CredentialId

/** Builds stable synthetic full-length identifiers from short human-readable test labels. */
@Req("NFR-SEC-041")
internal fun testCredentialIdFromLabel(
    label: String,
    credentialIdFactory: (ByteArray) -> CredentialId = { CredentialId.fromByteArray(it) },
    afterTemporaryBuffersErasedForTest: ((ByteArray, ByteArray) -> Unit)? = null,
): CredentialId {
    val labelBytes = label.toByteArray(Charsets.UTF_8)
    val credentialBytes = labelBytes.copyOf(maxOf(CredentialId.MIN_CREDENTIAL_ID_BYTES, labelBytes.size))
    return try {
        credentialIdFactory(credentialBytes)
    } finally {
        labelBytes.fill(0)
        credentialBytes.fill(0)
        afterTemporaryBuffersErasedForTest?.invoke(labelBytes, credentialBytes)
    }
}
