package com.chimali.core.security.impl

import com.chimali.core.common.annotation.Req
import com.chimali.core.security.api.MasterSeedGenerator
import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertNotSame
import kotlin.test.assertTrue

/** Reusable conformance checks for implementations of the public mutable BIP39 boundary. */
abstract class MasterSeedGeneratorContractTest {
    protected abstract val masterSeedGenerator: MasterSeedGenerator

    @Test
    @Req("NFR-SEC-041")
    fun generateMnemonicReturnsFreshMutableInterfaceOwners() {
        val first = masterSeedGenerator.generateMnemonic()
        val second = masterSeedGenerator.generateMnemonic()
        try {
            assertEquals(24, first.count { it == ' ' } + 1)
            assertEquals(24, second.count { it == ' ' } + 1)
            assertNotSame(first, second)

            first.fill('\u0000')
            assertTrue(second.any { it != '\u0000' }, "clearing one phrase must not clear another returned owner")
        } finally {
            first.fill('\u0000')
            second.fill('\u0000')
        }
    }

    @Test
    @Req("NFR-SEC-041")
    fun deriveSeedBorrowsTheMnemonicAndReturnsFreshMutableInterfaceOwners() {
        val mnemonic = ("abandon ".repeat(23) + "art").toCharArray()
        val borrowedCopy = mnemonic.copyOf()
        var first: ByteArray? = null
        var second: ByteArray? = null
        try {
            first = masterSeedGenerator.deriveSeed(mnemonic)
            second = masterSeedGenerator.deriveSeed(mnemonic)

            assertEquals(64, first.size)
            assertNotSame(first, second)
            assertContentEquals(first, second)
            assertContentEquals(borrowedCopy, mnemonic)

            first.fill(0)
            assertTrue(second.any { it != 0.toByte() }, "clearing one seed must not clear another returned owner")
            assertContentEquals(borrowedCopy, mnemonic)
        } finally {
            mnemonic.fill('\u0000')
            borrowedCopy.fill('\u0000')
            first?.fill(0)
            second?.fill(0)
        }
    }
}
