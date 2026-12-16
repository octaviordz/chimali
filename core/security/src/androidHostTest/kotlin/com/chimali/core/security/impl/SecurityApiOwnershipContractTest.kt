package com.chimali.core.security.impl

import com.chimali.core.common.annotation.Req
import com.chimali.core.security.api.EncryptedMetadataService
import com.chimali.core.security.api.HdkChild
import com.chimali.core.security.api.HdkManager
import com.chimali.core.security.api.MasterSeedGenerator
import com.chimali.core.security.api.MetadataLookupTokenService
import com.chimali.core.security.hdkeys.HdkP256
import com.chimali.core.security.hdkeys.P256Group
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertNotSame
import kotlin.test.assertTrue

/**
 * Exercises the public security API ownership promises through interface-typed references.
 * Register every production implementation with these contract checks when one is added.
 */
@Req("NFR-SEC-041", "TR-AUTH-031")
class SecurityApiOwnershipContractTest {
    @Test
    fun `HDK manager API borrows inputs and returns caller-owned child buffers`() {
        val manager: HdkManager = HdkP256
        val localSecret = ByteArray(32) { (it + 1).toByte() }
        val parentScalar = ByteArray(32).also { it[31] = 1 }
        val parentPublic = P256Group.serializeElement(P256Group.G)
        val localSecretBefore = localSecret.copyOf()
        val parentScalarBefore = parentScalar.copyOf()
        val parentPublicBefore = parentPublic.copyOf()
        val invalidFactor = ByteArray(32)
        var child: HdkChild? = null
        var childScalar: ByteArray? = null

        try {
            child = manager.deriveChild(localSecret, parentPublic, 7u)
            childScalar = manager.deriveChildPrivateKey(parentScalar, child.factor)

            assertContentEquals(localSecretBefore, localSecret, "deriveChild must borrow the local secret")
            assertContentEquals(parentPublicBefore, parentPublic, "deriveChild must borrow the parent point")
            assertContentEquals(parentScalarBefore, parentScalar, "deriveChildPrivateKey must borrow the parent scalar")
            assertNotSame(parentPublic, child.publicKey)
            assertNotSame(localSecret, child.factor)
            assertNotSame(parentScalar, child.factor)
            assertNotSame(parentScalar, childScalar)
            assertNotSame(child.factor, childScalar)
            assertFailsWith<IllegalArgumentException> {
                manager.deriveChildPrivateKey(parentScalar, invalidFactor)
            }
            assertContentEquals(parentScalarBefore, parentScalar, "rejected derivation must preserve borrowed input")
            assertContentEquals(ByteArray(32), invalidFactor, "rejected derivation must not mutate borrowed factor")

            child.eraseFactor()
            childScalar.fill(0)
            assertContentEquals(ByteArray(32), child.factor)
            assertContentEquals(ByteArray(32), childScalar)
            assertContentEquals(parentPublicBefore, parentPublic)
            assertContentEquals(parentScalarBefore, parentScalar)
        } finally {
            child?.eraseFactor()
            childScalar?.fill(0)
            localSecret.fill(0)
            parentScalar.fill(0)
            parentPublic.fill(0)
            localSecretBefore.fill(0)
            parentScalarBefore.fill(0)
            parentPublicBefore.fill(0)
            invalidFactor.fill(0)
        }
    }

    @Test
    fun `encrypted metadata API borrows inputs and returns independent owned buffers`() {
        val implementation = AesGcmEncryptedMetadataService()
        val service: EncryptedMetadataService = implementation
        val key = ByteArray(32) { (it + 1).toByte() }
        val plaintext = "synthetic-api-contract-metadata".encodeToByteArray()
        val plaintextBefore = plaintext.copyOf()
        val associatedData = "synthetic-api-contract-rp".encodeToByteArray()
        val associatedDataBefore = associatedData.copyOf()
        var ciphertext: ByteArray? = null
        var decrypted: ByteArray? = null

        try {
            implementation.provisionKey(key)
            ciphertext = service.encrypt(plaintext, associatedData)
            decrypted = service.decrypt(ciphertext, associatedData)

            assertContentEquals(plaintextBefore, plaintext, "encrypt must borrow plaintext")
            assertContentEquals(associatedDataBefore, associatedData, "calls must borrow associated data")
            assertContentEquals(plaintextBefore, decrypted)
            assertNotSame(plaintext, ciphertext)
            assertNotSame(ciphertext, decrypted)

            ciphertext.fill(0)
            assertContentEquals(plaintextBefore, decrypted, "clearing ciphertext must not clear plaintext output")
        } finally {
            decrypted?.fill(0)
            ciphertext?.fill(0)
            plaintext.fill(0)
            plaintextBefore.fill(0)
            associatedData.fill(0)
            associatedDataBefore.fill(0)
            key.fill(0)
            implementation.clearKey()
        }
    }

    @Test
    fun `metadata token API borrows mutable text and returns independent caller owned tokens`() {
        val implementation = HmacMetadataLookupTokenService()
        val service: MetadataLookupTokenService = implementation
        val key = ByteArray(32) { (it + 3).toByte() }
        val mutableValue = StringBuilder("synthetic metadata label")
        val valueBefore = mutableValue.toString()
        var first: ByteArray? = null
        var second: ByteArray? = null

        try {
            implementation.provisionKey(key)
            first = service.generateToken(MetadataLookupTokenService.DOMAIN_LABEL, mutableValue)
            second = service.generateToken(MetadataLookupTokenService.DOMAIN_LABEL, mutableValue)

            assertEquals(valueBefore, mutableValue.toString(), "token generation must borrow the value")
            assertContentEquals(first, second)
            assertNotSame(first, second)

            first.fill(0)
            assertTrue(second.any { it != 0.toByte() }, "clearing one token must not clear another result")
        } finally {
            first?.fill(0)
            second?.fill(0)
            mutableValue.setLength(0)
            key.fill(0)
            implementation.clearKey()
        }
    }

    @Test
    fun `master seed generator API borrows mnemonic and returns distinct caller owned arrays`() {
        val implementation =
            Bip39MasterSeedGenerator(
                MutableNfkdNormalizer { source, destination -> source.forEach(destination::append) },
            )
        val generator: MasterSeedGenerator = implementation
        val mnemonic = generator.generateMnemonic()
        val mnemonicBefore = mnemonic.copyOf()
        var firstSeed: ByteArray? = null
        var secondSeed: ByteArray? = null

        try {
            firstSeed = generator.deriveSeed(mnemonic)
            secondSeed = generator.deriveSeed(mnemonic)

            assertEquals(24, mnemonic.count { it == ' ' } + 1)
            assertEquals(64, firstSeed.size)
            assertContentEquals(mnemonicBefore, mnemonic, "seed derivation must borrow the mnemonic")
            assertContentEquals(firstSeed, secondSeed)
            assertNotSame(firstSeed, secondSeed)

            firstSeed.fill(0)
            assertTrue(secondSeed.any { it != 0.toByte() }, "clearing one seed must not clear another result")
            assertFailsWith<IllegalArgumentException> { generator.generateMnemonic(12) }
        } finally {
            mnemonic.fill('\u0000')
            mnemonicBefore.fill('\u0000')
            firstSeed?.fill(0)
            secondSeed?.fill(0)
        }
    }
}
