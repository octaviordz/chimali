package com.chimali.fido2.data.transport

import org.junit.jupiter.api.Assertions.assertArrayEquals
import org.junit.jupiter.api.Assertions.assertThrows
import org.junit.jupiter.api.Test

class OwnedByteArrayCleanupTest {
    @Test
    fun `all owned arrays are cleared when processing fails before later arrays`() {
        val arrays = listOf(ByteArray(3) { 0x41 }, ByteArray(3) { 0x42 }, ByteArray(3) { 0x43 })

        assertThrows(IllegalStateException::class.java) {
            forEachAndClear(arrays) { index, _ ->
                if (index == 0) throw IllegalStateException("synthetic first-fragment failure")
            }
        }

        arrays.forEach { assertArrayEquals(byteArrayOf(0, 0, 0), it) }
    }
}
