@file:Suppress("MagicNumber")

package com.chimali.fido2.data.transport

import java.math.BigInteger
import java.security.AlgorithmParameters
import java.security.KeyFactory
import java.security.MessageDigest
import java.security.Signature
import java.security.spec.ECGenParameterSpec
import java.security.spec.ECPublicKeySpec

internal object PhysicalCorpusVectors {
    var makeCredentialRequest = createMakeCredentialRequest()
        private set
    var makeCredentialResponse = createMakeCredentialResponse()
        private set
    var getAssertionRequest = createGetAssertionRequest()
        private set
    var getAssertionResponse = createGetAssertionResponse()
        private set
    var getInfoRequest = byteArrayOf(0x04)
        private set
    var getInfoResponse = byteArrayOf(0, 0xA1.toByte(), 1, 0x81.toByte(), 0x67) + "FIDO_2_0".encodeToByteArray()
        private set

    /** Rebuilds fixtures after tests that deliberately clear their original array owners. */
    fun reset() {
        makeCredentialRequest = createMakeCredentialRequest()
        makeCredentialResponse = createMakeCredentialResponse()
        getAssertionRequest = createGetAssertionRequest()
        getAssertionResponse = createGetAssertionResponse()
        getInfoRequest = byteArrayOf(0x04)
        getInfoResponse = byteArrayOf(0, 0xA1.toByte(), 1, 0x81.toByte(), 0x67) + "FIDO_2_0".encodeToByteArray()
    }

    fun clear() {
        makeCredentialRequest.fill(0)
        makeCredentialResponse.fill(0)
        getAssertionRequest.fill(0)
        getAssertionResponse.fill(0)
        getInfoRequest.fill(0)
        getInfoResponse.fill(0)
    }

    private fun createGetAssertionRequest(): ByteArray {
        val rpId = "example.com".encodeToByteArray()
        val clientDataHash = ByteArray(32) { (it + 1).toByte() }
        val credentialId = ByteArray(16) { (0xA0 + it).toByte() }
        val rpIdTextKey = "public-key".encodeToByteArray()
        return try {
            byteArrayOf(0x02, 0xA3.toByte(), 1, 0x6B) +
                rpId +
                byteArrayOf(2, 0x58, 0x20) +
                clientDataHash +
                byteArrayOf(3, 0x81.toByte(), 0xA2.toByte(), 0x64, 0x74, 0x79, 0x70, 0x65, 0x6A) +
                rpIdTextKey +
                byteArrayOf(0x62, 0x69, 0x64, 0x50) + credentialId
        } finally {
            rpId.fill(0)
            clientDataHash.fill(0)
            credentialId.fill(0)
            rpIdTextKey.fill(0)
        }
    }

    private fun createGetAssertionResponse(): ByteArray {
        val rpId = "example.com".encodeToByteArray()
        val rpIdHash = MessageDigest.getInstance("SHA-256").digest(rpId)
        val clientDataHash = ByteArray(32) { (it + 1).toByte() }
        val authenticatorData = rpIdHash + byteArrayOf(1, 0, 0, 0, 0)
        val signature =
            (
                "3046022100E1468C2B5215BD30923C5AAFDDE652A4E393EB8D0D0FAA848D7B2BA46C5AD17B" +
                    "022100C0DDDCC31808E08280BDAAF5CCE375552FB139DED9DB8408ACDE599EAE49EDE2"
            ).hexBytes()
        val parameters = AlgorithmParameters.getInstance("EC").apply { init(ECGenParameterSpec("secp256r1")) }
        val key =
            KeyFactory.getInstance("EC").generatePublic(
                ECPublicKeySpec(
                    java.security.spec.ECPoint(
                        BigInteger("6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296", 16),
                        BigInteger("4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5", 16),
                    ),
                    parameters.getParameterSpec(java.security.spec.ECParameterSpec::class.java),
                ),
            )
        val verifier = Signature.getInstance("SHA256withECDSA")
        verifier.initVerify(key)
        val signedMessage = authenticatorData + clientDataHash
        return try {
            verifier.update(signedMessage)
            check(verifier.verify(signature)) { "GetAssertion signature fixture is invalid" }
            byteArrayOf(0, 0xA2.toByte(), 2, 0x58, authenticatorData.size.toByte()) +
                authenticatorData + byteArrayOf(3, 0x58, signature.size.toByte()) + signature
        } finally {
            rpId.fill(0)
            rpIdHash.fill(0)
            clientDataHash.fill(0)
            authenticatorData.fill(0)
            signedMessage.fill(0)
            signature.fill(0)
        }
    }

    private fun createMakeCredentialRequest(): ByteArray {
        val clientDataHash = ByteArray(32) { (it + 1).toByte() }
        val rpId = "example.com".encodeToByteArray()
        val rpName = "Example".encodeToByteArray()
        val userId = ByteArray(16) { (it + 1).toByte() }
        val userName = "alice".encodeToByteArray()
        val displayName = "Alice Example".encodeToByteArray()
        val rpIdNameKey = "public-key".encodeToByteArray()
        return try {
            byteArrayOf(1, 0xA4.toByte(), 1, 0x58, 0x20) + clientDataHash +
                byteArrayOf(2, 0xA2.toByte(), 0x62, 0x69, 0x64, 0x6B) + rpId +
                byteArrayOf(0x64, 0x6E, 0x61, 0x6D, 0x65, 0x67) + rpName +
                byteArrayOf(3, 0xA3.toByte(), 0x62, 0x69, 0x64, 0x50) + userId +
                byteArrayOf(0x64, 0x6E, 0x61, 0x6D, 0x65, 0x65) + userName +
                byteArrayOf(0x6B, 0x64, 0x69, 0x73, 0x70, 0x6C, 0x61, 0x79, 0x4E, 0x61, 0x6D, 0x65, 0x6D) +
                displayName + byteArrayOf(4, 0x81.toByte(), 0xA2.toByte(), 0x64, 0x74, 0x79, 0x70, 0x65, 0x6A) +
                rpIdNameKey + byteArrayOf(0x63, 0x61, 0x6C, 0x67, 0x26)
        } finally {
            clientDataHash.fill(0)
            rpId.fill(0)
            rpName.fill(0)
            userId.fill(0)
            userName.fill(0)
            displayName.fill(0)
            rpIdNameKey.fill(0)
        }
    }

    private fun createMakeCredentialResponse(): ByteArray {
        val rpId = "example.com".encodeToByteArray()
        val rpIdHash = MessageDigest.getInstance("SHA-256").digest(rpId)
        val credentialId = ByteArray(16) { (0xA0 + it).toByte() }
        val xCoordinate =
            "6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296".hexBytes()
        val yCoordinate =
            "4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5".hexBytes()
        val cosePublicKey =
            byteArrayOf(0xA5.toByte(), 1, 2, 3, 0x26, 0x20, 1, 0x21, 0x58, 0x20) +
                xCoordinate +
                byteArrayOf(0x22, 0x58, 0x20) +
                yCoordinate
        val authData =
            rpIdHash + byteArrayOf(0x41, 0, 0, 0, 0) + ByteArray(16) +
                byteArrayOf(0, credentialId.size.toByte()) + credentialId + cosePublicKey
        val attestationFormat = "none".encodeToByteArray()
        return try {
            check(authData.size == 148)
            byteArrayOf(0, 0xA3.toByte(), 1, 0x64) + attestationFormat +
                byteArrayOf(2, 0x58, authData.size.toByte()) + authData + byteArrayOf(3, 0xA0.toByte())
        } finally {
            rpId.fill(0)
            rpIdHash.fill(0)
            credentialId.fill(0)
            xCoordinate.fill(0)
            yCoordinate.fill(0)
            cosePublicKey.fill(0)
            authData.fill(0)
            attestationFormat.fill(0)
        }
    }

    private fun String.hexBytes(): ByteArray = chunked(2).map { it.toInt(16).toByte() }.toByteArray()
}
