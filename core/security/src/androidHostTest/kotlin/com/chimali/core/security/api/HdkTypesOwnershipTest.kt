package com.chimali.core.security.api

import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertTrue

class HdkTypesOwnershipTest {
    @Test
    fun `key pair erases caller-owned private scalar and keeps public point`() {
        val privateKey = ByteArray(32) { (it + 1).toByte() }
        val publicKey = ByteArray(65) { (it + 2).toByte() }
        val publicBefore = publicKey.copyOf()
        val keyPair = HdkKeyPair(privateKey, publicKey)

        try {
            assertEquals("HdkKeyPair([redacted])", keyPair.toString())
            keyPair.erasePrivateKey()

            assertTrue(privateKey.all { it == 0.toByte() })
            assertContentEquals(publicBefore, publicKey)
            assertEquals(31, keyPair.hashCode())
        } finally {
            privateKey.fill(0)
            publicKey.fill(0)
            publicBefore.fill(0)
        }
    }

    @Test
    fun `child erases caller-owned factor and keeps public point`() {
        val publicKey = ByteArray(65) { (it + 3).toByte() }
        val factor = ByteArray(32) { (it + 4).toByte() }
        val publicBefore = publicKey.copyOf()
        val child = HdkChild(publicKey, factor)

        try {
            assertEquals("HdkChild([redacted])", child.toString())
            child.eraseFactor()

            assertTrue(factor.all { it == 0.toByte() })
            assertContentEquals(publicBefore, publicKey)
            assertEquals(31, child.hashCode())
        } finally {
            publicKey.fill(0)
            factor.fill(0)
            publicBefore.fill(0)
        }
    }
}
