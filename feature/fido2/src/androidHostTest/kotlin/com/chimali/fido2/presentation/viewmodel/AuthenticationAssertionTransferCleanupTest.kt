package com.chimali.fido2.presentation.viewmodel

import com.chimali.core.common.result.DomainError
import com.chimali.core.common.result.Outcome
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.core.domain.valueobject.RpId
import com.chimali.fido2.domain.model.AssertionObject
import com.chimali.fido2.domain.model.PublicKeyCredentialDescriptor
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertNotNull
import kotlin.test.assertNull

class AuthenticationAssertionTransferCleanupTest {
    @Test
    fun `successful assertion is erased when the response owner rejects transfer`() {
        val authData = ByteArray(37) { 0x31 }
        val signature = ByteArray(64) { 0x42 }
        val credential =
            PublicKeyCredentialDescriptor.create(
                id = CredentialId.fromByteArray("synthetic-credential".encodeToByteArray()),
            )
        val assertion = AssertionObject(credential, authData, signature, user = null)

        eraseAssertionUnlessTransferred(Outcome.Success(assertion), transferred = false)

        assertContentEquals(ByteArray(37), authData)
        assertContentEquals(ByteArray(64), signature)
        assertNull(assertion.credentialIdBytesCopy())
    }

    @Test
    fun `successful assertion remains intact after the response owner accepts transfer`() {
        val assertion =
            AssertionObject.createTest(
                credentialId = CredentialId.fromByteArray("synthetic-credential".encodeToByteArray()),
                rpId = RpId("example.test"),
            )
        val authDataBefore = assertion.authData.copyOf()
        val signatureBefore = assertion.signature.copyOf()
        val credentialIdBefore = assertNotNull(assertion.credentialIdBytesCopy())

        eraseAssertionUnlessTransferred(Outcome.Success(assertion), transferred = true)

        assertContentEquals(authDataBefore, assertion.authData)
        assertContentEquals(signatureBefore, assertion.signature)
        assertNotNull(assertion.credentialIdBytesCopy())
        assertContentEquals(credentialIdBefore, assertion.credentialIdBytesCopy())
    }

    @Test
    fun `error outcomes require no assertion cleanup`() {
        eraseAssertionUnlessTransferred(
            Outcome.Error(DomainError.OperationCanceled("Synthetic cancellation")),
            transferred = false,
        )
    }
}
