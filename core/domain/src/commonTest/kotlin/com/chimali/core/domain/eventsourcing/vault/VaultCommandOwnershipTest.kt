package com.chimali.core.domain.eventsourcing.vault

import kotlin.test.Test
import kotlin.test.assertContentEquals
import kotlin.test.assertEquals
import kotlin.test.assertIs
import kotlin.test.assertNull

class VaultCommandOwnershipTest {
    @Test
    fun `create command clear sensitive memory erases title and payload buffers`() {
        val command =
            VaultCommand.Create(
                id = "id",
                type = "NOTE",
                title = "sensitive title".toCharArray(),
                payload = byteArrayOf(1, 2, 3, -1),
                identityId = "identity",
            )

        command.clearSensitiveMemory()

        assertContentEquals(CharArray("sensitive title".length) { '\u0000' }, command.title)
        assertContentEquals(byteArrayOf(0, 0, 0, 0), command.payload)
    }

    @Test
    fun `update command clear sensitive memory erases present buffers and tolerates absent ones`() {
        val populated =
            VaultCommand.Update(
                id = "id",
                title = "sensitive".toCharArray(),
                payload = byteArrayOf(9, 8),
            )
        populated.clearSensitiveMemory()
        assertContentEquals(CharArray("sensitive".length) { '\u0000' }, populated.title)
        assertContentEquals(byteArrayOf(0, 0), populated.payload)

        val empty = VaultCommand.Update(id = "id")
        empty.clearSensitiveMemory()
        assertNull(empty.title)
        assertNull(empty.payload)

        val titleOnly = VaultCommand.Update(id = "id", title = "title-only".toCharArray())
        titleOnly.clearSensitiveMemory()
        assertContentEquals(CharArray("title-only".length) { '\u0000' }, titleOnly.title)
        assertNull(titleOnly.payload)

        val payloadOnly = VaultCommand.Update(id = "id", payload = byteArrayOf(4, 5))
        payloadOnly.clearSensitiveMemory()
        assertNull(payloadOnly.title)
        assertContentEquals(byteArrayOf(0, 0), payloadOnly.payload)
    }

    @Test
    fun `delete command clear sensitive memory is a no-op`() {
        val command = VaultCommand.Delete(id = "id")
        command.clearSensitiveMemory()
        assertIs<VaultCommand.Delete>(command)
        assertEquals("id", command.id)
    }
}
