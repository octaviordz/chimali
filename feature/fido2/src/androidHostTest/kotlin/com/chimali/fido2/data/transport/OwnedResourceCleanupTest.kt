package com.chimali.fido2.data.transport

import org.junit.jupiter.api.Assertions.assertArrayEquals
import org.junit.jupiter.api.Assertions.assertEquals
import org.junit.jupiter.api.Assertions.assertFalse
import org.junit.jupiter.api.Assertions.assertThrows
import org.junit.jupiter.api.Assertions.assertTrue
import org.junit.jupiter.api.Test

class OwnedResourceCleanupTest {
    @Test
    fun `permission setup failure clears all six original physical corpus arrays`() {
        PhysicalCorpusVectors.reset()
        val originalArrays =
            listOf(
                PhysicalCorpusVectors.makeCredentialRequest,
                PhysicalCorpusVectors.makeCredentialResponse,
                PhysicalCorpusVectors.getAssertionRequest,
                PhysicalCorpusVectors.getAssertionResponse,
                PhysicalCorpusVectors.getInfoRequest,
                PhysicalCorpusVectors.getInfoResponse,
            )
        originalArrays.forEach { original -> assertTrue(original.any { it != 0.toByte() }) }

        try {
            val failure =
                assertThrows(IllegalStateException::class.java) {
                    withOwnedResource(
                        acquire = { PhysicalCorpusVectors },
                        setup = { error("synthetic shell permission adoption failure") },
                        releaseSetup = {},
                        clear = { it.clear() },
                        action = { error("action must not run when setup fails") },
                    )
                }

            assertEquals("synthetic shell permission adoption failure", failure.message)
            originalArrays.forEach { original -> assertTrue(original.all { it == 0.toByte() }) }
        } finally {
            PhysicalCorpusVectors.reset()
        }
    }

    @Test
    fun `permission setup failure releases setup and clears all original corpus arrays`() {
        val originals = List(6) { index -> ByteArray(4) { (index + 1).toByte() } }
        var setupAttempted = false
        var releaseAttempted = false
        var actionStarted = false

        val failure =
            assertThrows(IllegalStateException::class.java) {
                withOwnedResource(
                    acquire = { originals },
                    setup = {
                        setupAttempted = true
                        error("synthetic shell permission adoption failure")
                    },
                    releaseSetup = { releaseAttempted = true },
                    clear = { arrays -> arrays.forEach { it.fill(0) } },
                    action = { actionStarted = true },
                )
            }

        assertEquals("synthetic shell permission adoption failure", failure.message)
        assertTrue(setupAttempted)
        assertTrue(releaseAttempted)
        assertFalse(actionStarted)
        assertEquals(6, originals.size)
        originals.forEach { assertArrayEquals(ByteArray(4), it) }
    }

    @Test
    fun `cleanup still clears ownership when setup release fails`() {
        val originals = List(6) { index -> ByteArray(4) { (index + 1).toByte() } }

        assertThrows(IllegalStateException::class.java) {
            withOwnedResource(
                acquire = { originals },
                setup = {},
                releaseSetup = { error("synthetic shell permission release failure") },
                clear = { arrays -> arrays.forEach { it.fill(0) } },
                action = {},
            )
        }

        originals.forEach { assertArrayEquals(ByteArray(4), it) }
    }
}
