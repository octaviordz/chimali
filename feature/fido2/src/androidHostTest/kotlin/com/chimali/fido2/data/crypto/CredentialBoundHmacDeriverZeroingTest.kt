package com.chimali.fido2.data.crypto

import com.chimali.core.common.annotation.Req
import com.chimali.core.security.api.MasterSeedProvider
import io.mockk.coEvery
import io.mockk.mockk
import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertFailsWith
import kotlin.test.assertTrue
import kotlinx.coroutines.CancellationException
import kotlinx.coroutines.test.runTest

/**
 * T020 — Ownership and borrowed-buffer checks for local credential-bound PRF derivation.
 */
@Req("NFR-SEC-040")
class CredentialBoundHmacDeriverZeroingTest {
    private val masterSeedProvider: MasterSeedProvider = mockk()
    private val processor = CredentialBoundHmacDeriver(masterSeedProvider)

    private fun stubSessionOwner() {
        coEvery {
            masterSeedProvider.withSessionOwner(any(), any(), any<suspend (Long) -> ByteArray?>())
        } coAnswers {
            thirdArg<suspend (Long) -> ByteArray?>().invoke(1L)
        }
    }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    fun `derive rejects multi-salt input before session access`() =
        runTest {
            val multiSalt = ByteArray(64) { it.toByte() }

            assertFailsWith<IllegalArgumentException> {
                processor.derive("synthetic-credential", multiSalt)
            }
            assertTrue(multiSalt.any { it != 0.toByte() }, "Rejected borrowed input remains caller-owned")
        }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    fun `derive preserves borrowed salt and returns expected output`() =
        runTest {
            val rootCopy = ByteArray(32) { 0xAA.toByte() }
            stubSessionOwner()
            coEvery { masterSeedProvider.getMasterSeed() } returns rootCopy

            val salt = ByteArray(32) { it.toByte() }
            val borrowedSalt = salt.copyOf()
            var expected: ByteArray? = referenceOutput(ByteArray(32) { 0xAA.toByte() }, "test-credential", borrowedSalt)
            var actual: ByteArray? = null

            try {
                actual = processor.derive("test-credential", salt)

                assertContentEquals(expected, actual)
                assertContentEquals(borrowedSalt, salt, "Borrowed caller salt must remain unchanged")
            } finally {
                actual?.fill(0)
                expected?.fill(0)
                borrowedSalt.fill(0)
                salt.fill(0)
            }
        }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    fun `derive erases its owned root copy`() =
        runTest {
            val rootCopy = ByteArray(32) { 0xAA.toByte() }
            stubSessionOwner()
            coEvery { masterSeedProvider.getMasterSeed() } returns rootCopy

            processor.derive("test-credential", ByteArray(32) { 0x01.toByte() })?.fill(0)

            assertTrue(rootCopy.all { it == 0.toByte() }, "The owned root copy must be erased")
        }

    /** @see NFR-SEC-041 and TR-AUTH-031 */
    @Test
    fun `derive erases result when session owner cancels during result handoff`() =
        runTest {
            val rootCopy = ByteArray(32) { 0x5A.toByte() }
            val salt = ByteArray(32) { 0x26.toByte() }
            var discardedOutput: ByteArray? = null
            coEvery {
                masterSeedProvider.withSessionOwner(any(), any(), any<suspend (Long) -> ByteArray?>())
            } coAnswers {
                discardedOutput = thirdArg<suspend (Long) -> ByteArray?>().invoke(1L)
                throw CancellationException("synthetic cancellation at owner handoff")
            }
            coEvery { masterSeedProvider.getMasterSeed() } returns rootCopy

            try {
                assertFailsWith<CancellationException> { processor.derive("synthetic-credential", salt) }

                assertTrue(discardedOutput?.all { it == 0.toByte() } == true, "Discarded session result must be erased")
                assertTrue(rootCopy.all { it == 0.toByte() }, "Owned root copy must also be erased")
                assertTrue(salt.any { it != 0.toByte() }, "Borrowed salt remains unchanged")
            } finally {
                discardedOutput?.fill(0)
                rootCopy.fill(0)
                salt.fill(0)
            }
        }

    private fun referenceOutput(
        root: ByteArray,
        credentialId: String,
        salt: ByteArray,
    ): ByteArray {
        val domainSeparator = "hmac-secret".toByteArray()
        val credentialBytes = credentialId.toByteArray()
        val credentialInput = domainSeparator + credentialBytes
        domainSeparator.fill(0)
        credentialBytes.fill(0)
        var secret: ByteArray? = null
        return try {
            secret = hmac(root, credentialInput)
            hmac(requireNotNull(secret), salt)
        } finally {
            credentialInput.fill(0)
            root.fill(0)
            secret?.fill(0)
        }
    }

    private fun hmac(
        key: ByteArray,
        data: ByteArray,
    ): ByteArray {
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(SecretKeySpec(key, "HmacSHA256"))
        return mac.doFinal(data)
    }
}
