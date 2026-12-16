package com.chimali.fido2.testing

import com.chimali.core.domain.valueobject.CredentialId
import kotlin.test.Test
import kotlin.test.assertContentEquals

class TestCredentialIdsOwnershipTest {
    @Test
    fun `helper erases temporary encoding buffers while returned credential id remains usable`() {
        val label = "synthetic-test-credential"
        val labelBytes = label.toByteArray(Charsets.UTF_8)
        val expectedCredentialBytes =
            labelBytes.copyOf(maxOf(CredentialId.MIN_CREDENTIAL_ID_BYTES, labelBytes.size))
        labelBytes.fill(0)

        val credentialId =
            testCredentialIdFromLabel(label) { erasedLabelBytes, erasedCredentialBytes ->
                assertContentEquals(ByteArray(erasedLabelBytes.size), erasedLabelBytes)
                assertContentEquals(ByteArray(erasedCredentialBytes.size), erasedCredentialBytes)
            }
        val returnedBytes = credentialId.toByteArray()

        try {
            assertContentEquals(expectedCredentialBytes, returnedBytes)
        } finally {
            expectedCredentialBytes.fill(0)
            returnedBytes.fill(0)
        }
    }
}
