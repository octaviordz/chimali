package com.chimali.core.domain.eventsourcing.vault

import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertFalse
import kotlin.test.assertTrue

class VaultStateOwnershipTest {
    @Test
    fun `state equality compares mutable content and hash code follows equality`() {
        val original = VaultState("id", "NOTE", "title".toCharArray(), byteArrayOf(1, -2), "identity", false, 7)

        fun changed(
            id: String = original.id,
            type: String = original.type,
            title: CharArray = original.title.copyOf(),
            payload: ByteArray = original.payload.copyOf(),
            identityId: String = original.identityId,
            isDeleted: Boolean = original.isDeleted,
            sequenceNumber: Long = original.sequenceNumber,
        ) = VaultState(id, type, title, payload, identityId, isDeleted, sequenceNumber)

        val equal = changed()
        val differences =
            listOf(
                changed(id = "other"),
                changed(type = "PASSWORD"),
                changed(title = "other".toCharArray()),
                changed(payload = byteArrayOf(3)),
                changed(identityId = "other"),
                changed(isDeleted = true),
                changed(sequenceNumber = 8),
            )
        try {
            assertTrue(original == original)
            assertFalse(original.equals("not a VaultState"))
            assertEquals(original, equal)
            assertEquals(original.hashCode(), equal.hashCode())
            differences.forEach { assertFalse(original == it) }
        } finally {
            original.clearSensitiveMemory()
            equal.clearSensitiveMemory()
            differences.forEach(VaultState::clearSensitiveMemory)
        }
    }

    @Test
    fun `clear sensitive memory erases title and payload buffers`() {
        val state = VaultState("id", "NOTE", "sensitive".toCharArray(), byteArrayOf(1, 2, 3), "identity")
        state.clearSensitiveMemory()

        assertContentEquals(CharArray("sensitive".length) { '\u0000' }, state.title)
        assertContentEquals(byteArrayOf(0, 0, 0), state.payload)
    }
}
