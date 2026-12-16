package com.chimali.fido2.testing

import com.chimali.core.domain.valueobject.CredentialId
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertFailsWith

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

    @Test
    fun `helper erases temporary buffers when credential id construction fails`() {
        val label = "synthetic-failure-credential"
        val expectedLabelBytes = label.toByteArray(Charsets.UTF_8)
        val expectedCredentialBytes =
            expectedLabelBytes.copyOf(maxOf(CredentialId.MIN_CREDENTIAL_ID_BYTES, expectedLabelBytes.size))
        var erasedLabelBytes: ByteArray? = null
        var erasedCredentialBytes: ByteArray? = null

        try {
            assertFailsWith<IllegalStateException> {
                testCredentialIdFromLabel(
                    label = label,
                    credentialIdFactory = { bytes ->
                        assertContentEquals(expectedCredentialBytes, bytes)
                        error("synthetic construction failure")
                    },
                    afterTemporaryBuffersErasedForTest = { labelBuffer, credentialBuffer ->
                        erasedLabelBytes = labelBuffer
                        erasedCredentialBytes = credentialBuffer
                    },
                )
            }

            assertContentEquals(ByteArray(expectedLabelBytes.size), erasedLabelBytes)
            assertContentEquals(ByteArray(expectedCredentialBytes.size), erasedCredentialBytes)
        } finally {
            expectedLabelBytes.fill(0)
            expectedCredentialBytes.fill(0)
            erasedLabelBytes?.fill(0)
            erasedCredentialBytes?.fill(0)
        }
    }
}
