package com.chimali.core.security.impl

import com.chimali.core.security.api.EncryptedMetadataService
import java.security.SecureRandom
import kotlin.test.assertFailsWith
import org.junit.jupiter.api.AfterEach
import org.junit.jupiter.api.Assertions.assertArrayEquals
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertFalse
import org.junit.jupiter.api.Assertions.assertTrue
import org.junit.jupiter.api.BeforeEach
import org.junit.jupiter.api.Test

/**
 * Unit tests for AesGcmEncryptedMetadataService.
 *
 * Traceability:
 * - FR-006: Authenticated AES-GCM encryption for credential metadata with associated data binding.
 * - TR-AUTH-031: Cryptographic key hygiene, terminal erasure (clearKey), and unprovisioned key rejection.
 * - NFR-SEC-041: Protection against ciphertext tampering and truncated payload injection.
 */
class AesGcmEncryptedMetadataServiceTest {
    private lateinit var service: EncryptedMetadataService
    private lateinit var serviceOwner: AesGcmEncryptedMetadataService
    private lateinit var testKey: ByteArray

    @BeforeEach
    fun setup() {
        serviceOwner = AesGcmEncryptedMetadataService()
        service = serviceOwner
        testKey = ByteArray(32)
        SecureRandom().nextBytes(testKey)
        serviceOwner.provisionKey(testKey)
    }

    @AfterEach
    fun tearDown() {
        serviceOwner.clearKey()
        testKey.fill(0)
    }

    @Test
    fun `encrypt erases nonce and intermediate ciphertext after assembling caller output`() {
        val plaintext = "synthetic-encrypted-metadata".toByteArray()
        val plaintextSnapshot = plaintext.copyOf()
        val associatedData = "synthetic-rp-context".toByteArray()
        val associatedDataSnapshot = associatedData.copyOf()
        val ownedBuffers = mutableListOf<ByteArray>()

        val envelope =
            serviceOwner.encryptObserved(plaintext, associatedData) { ownedBuffers.addAll(it) }

        assertEquals(2, ownedBuffers.size)
        assertTrue(ownedBuffers.all { buffer -> buffer.all { it == 0.toByte() } })
        assertArrayEquals(plaintextSnapshot, plaintext)
        assertArrayEquals(associatedDataSnapshot, associatedData)
        assertTrue(envelope.any { it != 0.toByte() })
    }

    @Test
    fun `encrypt erases nonce when provider rejects the provisioned key`() {
        val invalidKey = ByteArray(15) { 1 }
        val plaintext = "synthetic-encryption-input".toByteArray()
        val ownedBuffers = mutableListOf<ByteArray>()
        serviceOwner.provisionKey(invalidKey)

        try {
            assertFailsWith<java.security.InvalidKeyException> {
                serviceOwner.encryptObserved(plaintext, null) { ownedBuffers.addAll(it) }
            }

            assertEquals(1, ownedBuffers.size)
            assertTrue(ownedBuffers.single().all { it == 0.toByte() })
            assertArrayEquals("synthetic-encryption-input".toByteArray(), plaintext)
        } finally {
            invalidKey.fill(0)
            plaintext.fill(0)
        }
    }

    @Test
    fun `decrypt erases nonce and ciphertext slice after successful decryption`() {
        val plaintext = "synthetic-decrypted-metadata".toByteArray()
        val associatedData = "synthetic-rp-context".toByteArray()
        val envelope = service.encrypt(plaintext, associatedData)
        val envelopeSnapshot = envelope.copyOf()
        val ownedBuffers = mutableListOf<ByteArray>()

        val decrypted =
            serviceOwner.decryptObserved(envelope, associatedData) { ownedBuffers.addAll(it) }

        assertEquals(2, ownedBuffers.size)
        assertTrue(ownedBuffers.all { buffer -> buffer.all { it == 0.toByte() } })
        assertArrayEquals(plaintext, decrypted)
        assertArrayEquals(envelopeSnapshot, envelope)
        decrypted.fill(0)
    }

    @Test
    fun `decrypt erases nonce and ciphertext slice after authentication failure`() {
        val plaintext = "synthetic-decrypted-metadata".toByteArray()
        val envelope = service.encrypt(plaintext, "expected-rp".toByteArray())
        val ownedBuffers = mutableListOf<ByteArray>()

        assertFailsWith<SecurityException> {
            serviceOwner.decryptObserved(envelope, "different-rp".toByteArray()) {
                ownedBuffers.addAll(it)
            }
        }

        assertEquals(2, ownedBuffers.size)
        assertTrue(ownedBuffers.all { buffer -> buffer.all { it == 0.toByte() } })
    }

    @Test
    fun `encrypt and decrypt with associated data succeeds`() {
        val plaintext = "test_value".toByteArray()
        val associatedData = "rp_id".toByteArray()

        val ciphertext = service.encrypt(plaintext, associatedData)
        val decrypted = service.decrypt(ciphertext, associatedData)

        assertArrayEquals(plaintext, decrypted)
    }

    @Test
    fun `encrypt and decrypt without associated data succeeds`() {
        val plaintext = "test_value".toByteArray()

        val ciphertext = service.encrypt(plaintext, null)
        val decrypted = service.decrypt(ciphertext, null)

        assertArrayEquals(plaintext, decrypted)
    }

    @Test
    fun `encrypted metadata borrows inputs and returns independently owned arrays`() {
        val plaintext = "synthetic-sensitive-metadata".toByteArray()
        val plaintextSnapshot = plaintext.copyOf()
        val associatedData = "synthetic-rp-context".toByteArray()
        val associatedDataSnapshot = associatedData.copyOf()

        val ciphertext = service.encrypt(plaintext, associatedData)
        val ciphertextSnapshot = ciphertext.copyOf()
        val decrypted = service.decrypt(ciphertext, associatedData)

        assertFalse(plaintext === ciphertext)
        assertFalse(ciphertext === decrypted)
        assertArrayEquals(plaintextSnapshot, plaintext)
        assertArrayEquals(associatedDataSnapshot, associatedData)
        assertArrayEquals(ciphertextSnapshot, ciphertext)
        assertArrayEquals(plaintextSnapshot, decrypted)

        plaintext.fill(0)
        associatedData.fill(0)
        ciphertext.fill(0)
        assertArrayEquals(plaintextSnapshot, decrypted)
        decrypted.fill(0)
    }

    @Test
    fun `decrypt fails with different associated data`() {
        val plaintext = "test_value".toByteArray()
        val associatedData = "rp_id".toByteArray()
        val wrongAssociatedData = "other_rp_id".toByteArray()

        val ciphertext = service.encrypt(plaintext, associatedData)

        val exception =
            assertFailsWith<SecurityException> {
                service.decrypt(ciphertext, wrongAssociatedData)
            }
        assertEquals("Authentication failed: data may be tampered", exception.message)
    }

    @Test
    fun `encrypt uses unique nonces`() {
        val plaintext = "test_value".toByteArray()
        val associatedData = "rp_id".toByteArray()

        val ciphertext1 = service.encrypt(plaintext, associatedData)
        val ciphertext2 = service.encrypt(plaintext, associatedData)

        // Version is byte 0, nonce is bytes 1-12. If nonces are unique, ciphertexts will differ.
        assertFalse(ciphertext1.contentEquals(ciphertext2))
    }

    @Test
    fun `tampering with ciphertext fails decryption`() {
        val plaintext = "test_value".toByteArray()
        val associatedData = "rp_id".toByteArray()

        val ciphertext = service.encrypt(plaintext, associatedData)

        // Flip one bit in the ciphertext part
        ciphertext[ciphertext.size - 1] = (ciphertext[ciphertext.size - 1].toInt() xor 1).toByte()

        val exception =
            assertFailsWith<SecurityException> {
                service.decrypt(ciphertext, associatedData)
            }
        assertEquals("Authentication failed: data may be tampered", exception.message)
    }

    @Test
    fun `tampering with nonce fails decryption`() {
        val plaintext = "test_value".toByteArray()
        val associatedData = "rp_id".toByteArray()

        val ciphertext = service.encrypt(plaintext, associatedData)

        // Modify the nonce
        ciphertext[1] = (ciphertext[1].toInt() xor 1).toByte()

        val exception =
            assertFailsWith<SecurityException> {
                service.decrypt(ciphertext, associatedData)
            }
        assertEquals("Authentication failed: data may be tampered", exception.message)
    }

    @Test
    fun `unsupported version fails decryption`() {
        val plaintext = "test_value".toByteArray()
        val associatedData = "rp_id".toByteArray()

        val ciphertext = service.encrypt(plaintext, associatedData)

        // Modify the version byte
        ciphertext[0] = (EncryptedMetadataService.VERSION_1 + 1).toByte()

        assertFailsWith<IllegalArgumentException> {
            service.decrypt(ciphertext, associatedData)
        }
    }

    // Requirement: TR-AUTH-031 (Rejection of unprovisioned encryption key)
    @Test
    fun `encrypt without provisioned key fails with illegal state`() {
        val unprovisionedService = AesGcmEncryptedMetadataService()
        val exception =
            assertFailsWith<IllegalStateException> {
                unprovisionedService.encrypt("data".toByteArray(), null)
            }
        assertEquals("Encryption key not provisioned", exception.message)
    }

    // Requirement: TR-AUTH-031 (Rejection of unprovisioned decryption key)
    @Test
    fun `decrypt without provisioned key fails with illegal state`() {
        val unprovisionedService = AesGcmEncryptedMetadataService()
        val dummyCiphertext = byteArrayOf(EncryptedMetadataService.VERSION_1.toByte()) + ByteArray(20)
        val exception =
            assertFailsWith<IllegalStateException> {
                unprovisionedService.decrypt(dummyCiphertext, null)
            }
        assertEquals("Encryption key not provisioned", exception.message)
    }

    // Requirement: TR-AUTH-031, NFR-SEC-041 (Key zeroization and terminal erasure)
    @Test
    fun `clearKey drops key and prevents subsequent encryption and decryption`() {
        val plaintext = "test_value".toByteArray()
        val ciphertext = service.encrypt(plaintext, null)

        serviceOwner.clearKey()

        val encryptException =
            assertFailsWith<IllegalStateException> {
                service.encrypt(plaintext, null)
            }
        assertEquals("Encryption key not provisioned", encryptException.message)

        val decryptException =
            assertFailsWith<IllegalStateException> {
                service.decrypt(ciphertext, null)
            }
        assertEquals("Encryption key not provisioned", decryptException.message)
    }

    // Requirement: FR-006, NFR-SEC-041 (Truncated ciphertext rejection)
    @Test
    fun `ciphertext shorter than version and nonce fails with illegal argument`() {
        val tooShort = ByteArray(EncryptedMetadataService.NONCE_LENGTH_BYTES)

        val exception =
            assertFailsWith<IllegalArgumentException> {
                service.decrypt(tooShort, null)
            }
        assertEquals("Invalid ciphertext length", exception.message)
    }
}
