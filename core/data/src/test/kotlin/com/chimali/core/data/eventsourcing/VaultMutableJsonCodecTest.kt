package com.chimali.core.data.eventsourcing

import com.chimali.core.domain.eventsourcing.Snapshot
import com.chimali.core.domain.eventsourcing.vault.VaultEvent
import com.chimali.core.domain.eventsourcing.vault.VaultState
import com.chimali.core.domain.eventsourcing.vault.clearSensitiveMemory
import kotlinx.datetime.Instant
import kotlinx.serialization.SerializationException
import org.junit.After
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertFalse
import org.junit.Assert.assertNull
import org.junit.Assert.assertThrows
import org.junit.Assert.assertTrue
import org.junit.Test

/** Compatibility and caller-ownership checks for production Vault persistence serialization. */
class VaultMutableJsonCodecTest {
    private val timestamp = Instant.parse("2026-09-09T00:00:00Z")
    private val title = "line\n\"秘密\"\\🔐".toCharArray()
    private val createdType = "com.chimali.core.domain.eventsourcing.vault.VaultEvent.Created"
    private val deletedType = "com.chimali.core.domain.eventsourcing.vault.VaultEvent.Deleted"

    @After
    fun eraseTitleFixture() {
        title.fill('\u0000')
    }

    @Test
    fun `event codec preserves frozen legacy JSON and decodes it into mutable owners`() {
        val events =
            mapOf(
                "created.json" to
                    VaultEvent.Created(
                        "aggregate",
                        1,
                        timestamp,
                        "PASSWORD",
                        title.copyOf(),
                        byteArrayOf(1, -2, 3),
                        "identity",
                    ),
                "updated.json" to
                    VaultEvent.Updated(
                        "aggregate",
                        2,
                        timestamp,
                        title.copyOf(),
                        byteArrayOf(3, -4),
                    ),
                "updated-null.json" to VaultEvent.Updated("aggregate", 2, timestamp, null, null),
            )

        events.forEach { (fixtureName, event) ->
            val expected = fixtureBytes(fixtureName)
            val encoded = VaultMutableJsonCodec.encodeEvent(event)
            try {
                assertArrayEquals(expected, encoded)
                val decoded = VaultMutableJsonCodec.decodeEvent(encoded)
                try {
                    assertEquals(event.aggregateId, decoded.aggregateId)
                    assertEquals(event.sequenceNumber, decoded.sequenceNumber)
                    assertTrue(eventsMatch(event, decoded))
                } finally {
                    decoded.clearSensitiveMemory()
                }
            } finally {
                expected.fill(0)
                encoded.fill(0)
                event.clearSensitiveMemory()
            }
        }
    }

    @Test
    fun `malformed event errors do not retain parser details or input markers`() {
        val marker = "synthetic invalid timestamp marker"
        val malformed =
            """
            {"eventType":"com.chimali.core.domain.eventsourcing.vault.VaultEvent.Deleted",
            "aggregateId":"aggregate","sequenceNumber":1,"timestamp":"$marker"}
            """.trimIndent().encodeToByteArray()
        try {
            val error =
                assertThrows(SerializationException::class.java) {
                    VaultMutableJsonCodec.decodeEvent(malformed)
                }
            assertNull(error.cause)
            assertFalse(error.toString().contains(marker))
        } finally {
            malformed.fill(0)
        }
    }

    @Test
    fun `snapshot codec preserves legacy nested JSON and round trips mutable fields`() {
        val state = VaultState("aggregate", "NOTE", title.copyOf(), byteArrayOf(1, -2, 3), "identity", false, 2)
        val snapshot = Snapshot("aggregate", 2, state, timestamp)
        val expected = fixtureBytes("snapshot.json")
        val encoded = VaultMutableJsonCodec.encodeSnapshot(snapshot)
        try {
            assertArrayEquals(expected, encoded)
            val decoded = VaultMutableJsonCodec.decodeSnapshot(encoded)
            try {
                assertEquals(snapshot.aggregateId, decoded.aggregateId)
                assertEquals(snapshot.sequenceNumber, decoded.sequenceNumber)
                assertEquals(snapshot.timestamp, decoded.timestamp)
                assertEquals(snapshot.state, decoded.state)
            } finally {
                decoded.state.clearSensitiveMemory()
            }
        } finally {
            expected.fill(0)
            encoded.fill(0)
            state.clearSensitiveMemory()
        }
    }

    @Test
    fun `snapshot codec omits default state fields like legacy serializer`() {
        val snapshot = Snapshot("aggregate", 1, VaultState(), timestamp)
        val encoded = VaultMutableJsonCodec.encodeSnapshot(snapshot)
        try {
            assertEquals(
                """{"aggregateId":"aggregate","sequenceNumber":1,"state":{},"timestamp":"$timestamp"}""",
                encoded.decodeToString(),
            )
            val decoded = VaultMutableJsonCodec.decodeSnapshot(encoded)
            try {
                assertEquals(VaultState(), decoded.state)
            } finally {
                decoded.state.clearSensitiveMemory()
            }
        } finally {
            encoded.fill(0)
        }
    }

    @Test
    fun `deleted events round trip and unsupported event type is sanitized`() {
        val event = VaultEvent.Deleted("aggregate", 3, timestamp)
        val encoded = VaultMutableJsonCodec.encodeEvent(event)
        try {
            assertEquals(
                """{"eventType":"$deletedType","aggregateId":"aggregate","sequenceNumber":3,""" +
                    """"timestamp":"$timestamp"}""",
                encoded.decodeToString(),
            )
            val decoded = VaultMutableJsonCodec.decodeEvent(encoded)
            try {
                assertTrue(decoded is VaultEvent.Deleted)
                assertEquals(event.aggregateId, decoded.aggregateId)
                assertEquals(event.sequenceNumber, decoded.sequenceNumber)
                assertEquals(event.timestamp, decoded.timestamp)
            } finally {
                decoded.clearSensitiveMemory()
            }
        } finally {
            encoded.fill(0)
        }

        assertDecodeEventRejected(
            createdJson(eventType = "\"unsupported-event-marker\""),
            "unsupported-event-marker",
        )
    }

    @Test
    fun `codec handles all JSON string escapes and nested scalar values`() {
        val escapedAggregate =
            buildString {
                append("quote")
                append('"')
                append(" slash/ backslash")
                append('\\')
                append(" backspace")
                append('\b')
                append(" formfeed")
                append('\u000c')
                append(" newline")
                append('\n')
                append(" return")
                append('\r')
                append(" tab")
                append('\t')
                append(" control")
                append('\u0001')
            }
        val escapedJson =
            buildString {
                append('"')
                append("quote")
                append('\\')
                append('"')
                append(" slash")
                append('\\')
                append('/')
                append(" backslash")
                append('\\')
                append('\\')
                append(" backspace")
                append('\\')
                append('b')
                append(" formfeed")
                append('\\')
                append('f')
                append(" newline")
                append('\\')
                append('n')
                append(" return")
                append('\\')
                append('r')
                append(" tab")
                append('\\')
                append('t')
                append(" control")
                append('\\')
                append('u')
                append("0001")
                append('"')
            }
        val bytes =
            createdJson(
                aggregateId = escapedJson,
                sequenceNumber = "-9",
                extraField = "\"extra\":[true,false,null,1.5,-2E+3]",
            ).encodeToByteArray()
        try {
            val decoded = VaultMutableJsonCodec.decodeEvent(bytes) as VaultEvent.Created
            try {
                assertEquals(escapedAggregate, decoded.aggregateId)
                assertEquals(-9L, decoded.sequenceNumber)
                assertArrayEquals(byteArrayOf(1, -2), decoded.payload)
            } finally {
                decoded.clearSensitiveMemory()
            }
        } finally {
            bytes.fill(0)
        }

        val escapedTitle =
            charArrayOf('"', '\\', '\b', '\u000c', '\n', '\r', '\t', '\u0001', '\uD83D', '\uDD10')
        val event =
            VaultEvent.Created(
                "aggregate",
                1,
                timestamp,
                "PASSWORD",
                escapedTitle.copyOf(),
                byteArrayOf(),
                "identity",
            )
        val encoded = VaultMutableJsonCodec.encodeEvent(event)
        try {
            val json = encoded.decodeToString()
            assertTrue(json.contains("\\\""))
            assertTrue(json.contains("\\\\"))
            assertTrue(json.contains("\\b"))
            assertTrue(json.contains("\\f"))
            assertTrue(json.contains("\\n"))
            assertTrue(json.contains("\\r"))
            assertTrue(json.contains("\\t"))
            assertTrue(json.contains("\\u0001"))
            val decoded = VaultMutableJsonCodec.decodeEvent(encoded) as VaultEvent.Created
            try {
                assertArrayEquals(escapedTitle, decoded.title)
            } finally {
                decoded.clearSensitiveMemory()
            }
        } finally {
            event.clearSensitiveMemory()
            escapedTitle.fill('\u0000')
            encoded.fill(0)
        }
    }

    @Test
    fun `snapshot codec decodes optional fields and both boolean values`() {
        val withFields =
            (
                """{"aggregateId":"aggregate","sequenceNumber":4,"state":{"id":"id","type":"NOTE","title":"secret",""" +
                    """"payload":[0,-1,127],"identityId":"identity","isDeleted":true,"sequenceNumber":5},""" +
                    """"timestamp":"$timestamp"}"""
            ).encodeToByteArray()
        try {
            val snapshot = VaultMutableJsonCodec.decodeSnapshot(withFields)
            try {
                assertEquals("id", snapshot.state.id)
                assertEquals("NOTE", snapshot.state.type)
                assertArrayEquals("secret".toCharArray(), snapshot.state.title)
                assertArrayEquals(byteArrayOf(0, -1, 127), snapshot.state.payload)
                assertEquals("identity", snapshot.state.identityId)
                assertTrue(snapshot.state.isDeleted)
                assertEquals(5L, snapshot.state.sequenceNumber)
            } finally {
                snapshot.state.clearSensitiveMemory()
            }
        } finally {
            withFields.fill(0)
        }

        val falseAndEmptyPayload =
            (
                """{"aggregateId":"aggregate","sequenceNumber":4,"state":{"isDeleted":false,"payload":[]},""" +
                    """"timestamp":"$timestamp"}"""
            ).encodeToByteArray()
        try {
            val snapshot = VaultMutableJsonCodec.decodeSnapshot(falseAndEmptyPayload)
            try {
                assertFalse(snapshot.state.isDeleted)
                assertArrayEquals(byteArrayOf(), snapshot.state.payload)
                assertEquals("", snapshot.state.id)
                assertEquals("", snapshot.state.type)
                assertArrayEquals(charArrayOf(), snapshot.state.title)
                assertEquals("", snapshot.state.identityId)
                assertEquals(0L, snapshot.state.sequenceNumber)
            } finally {
                snapshot.state.clearSensitiveMemory()
            }
        } finally {
            falseAndEmptyPayload.fill(0)
        }
    }

    @Test
    fun `malformed JSON encoding syntax escapes and trailing values are rejected safely`() {
        val invalidCases =
            listOf(
                "[]",
                "{} trailing-marker",
                "{\"eventType\":}",
                """{"eventType":"bad\q-marker"}""",
                """{"eventType":"bad\uZZZZ-marker"}""",
                """{"eventType":"bad\u12"}""",
                "{\"eventType\":1,}",
            )
        invalidCases.forEach { json -> assertDecodeEventRejected(json, "marker") }

        val invalidUtf8 = byteArrayOf(0xC3.toByte(), 0x28)
        try {
            val error =
                assertThrows(SerializationException::class.java) { VaultMutableJsonCodec.decodeEvent(invalidUtf8) }
            assertNull(error.cause)
        } finally {
            invalidUtf8.fill(0)
        }
    }

    @Test
    fun `event and snapshot accessors reject absent and wrongly typed fields`() {
        val invalidCreatedRecords =
            listOf(
                createdJson(aggregateId = "null"),
                createdJson(sequenceNumber = "\"1\""),
                createdJson(type = "1"),
                createdJson(title = "null"),
                createdJson(payload = "[1,\"2\"]"),
                createdJson(identityId = "false"),
                createdJson(removeIdentityId = true),
            )
        invalidCreatedRecords.forEach { json -> assertDecodeEventRejected(json, "secret-marker") }

        val invalidSnapshotStates =
            listOf(
                "[]",
                "{\"id\":1}",
                "{\"title\":1}",
                "{\"payload\":[\"1\"]}",
                "{\"isDeleted\":1}",
                "{\"sequenceNumber\":\"1\"}",
            )
        invalidSnapshotStates.forEach { state ->
            val json = """{"aggregateId":"aggregate","sequenceNumber":1,"state":$state,"timestamp":"$timestamp"}"""
            val bytes = json.encodeToByteArray()
            try {
                val error =
                    assertThrows(SerializationException::class.java) { VaultMutableJsonCodec.decodeSnapshot(bytes) }
                assertNull(error.cause)
                assertFalse(error.toString().contains("secret-marker"))
            } finally {
                bytes.fill(0)
            }
        }
    }

    @Test
    fun `encoder rejects malformed surrogate input without exposing it`() {
        val event =
            VaultEvent.Created(
                "aggregate",
                1,
                timestamp,
                "PASSWORD",
                charArrayOf('\uD800'),
                byteArrayOf(),
                "identity",
            )
        try {
            val error = assertThrows(SerializationException::class.java) { VaultMutableJsonCodec.encodeEvent(event) }
            assertNull(error.cause)
            assertFalse(error.toString().contains("D800"))
        } finally {
            event.clearSensitiveMemory()
        }
    }

    private fun eventsMatch(
        expected: VaultEvent,
        actual: VaultEvent,
    ): Boolean =
        when {
            expected is VaultEvent.Created && actual is VaultEvent.Created ->
                expected.type == actual.type &&
                    expected.identityId == actual.identityId &&
                    expected.title.contentEquals(actual.title) &&
                    expected.payload.contentEquals(actual.payload)
            expected is VaultEvent.Updated && actual is VaultEvent.Updated ->
                (
                    expected.title == null &&
                        actual.title == null ||
                        expected.title != null &&
                        actual.title != null &&
                        expected.title.contentEquals(actual.title)
                ) &&
                    (
                        expected.payload == null &&
                            actual.payload == null ||
                            expected.payload != null &&
                            actual.payload != null &&
                            expected.payload.contentEquals(actual.payload)
                    )
            expected is VaultEvent.Deleted && actual is VaultEvent.Deleted -> true
            else -> false
        }

    private fun fixtureBytes(name: String): ByteArray {
        val fileBytes =
            checkNotNull(javaClass.getResourceAsStream("/vault-legacy-metadata-v1/$name")).use { it.readBytes() }
        var length = fileBytes.size
        while (length > 0) {
            val lastByte = fileBytes[length - 1]
            if (lastByte != '\n'.code.toByte() && lastByte != '\r'.code.toByte()) break
            length--
        }
        return fileBytes.copyOf(length).also { fileBytes.fill(0) }
    }

    private fun createdJson(
        eventType: String = "\"$createdType\"",
        aggregateId: String = "\"aggregate\"",
        sequenceNumber: String = "1",
        timestampJson: String = "\"$timestamp\"",
        type: String = "\"PASSWORD\"",
        title: String = "\"secret-marker\"",
        payload: String = "[1,-2]",
        identityId: String = "\"identity\"",
        removeIdentityId: Boolean = false,
        extraField: String = "",
    ): String {
        val identityField = if (removeIdentityId) "" else ",\"identityId\":$identityId"
        val extra = if (extraField.isEmpty()) "" else ",$extraField"
        return buildString {
            append("""{"eventType":$eventType,"aggregateId":$aggregateId,""")
            append(""""sequenceNumber":$sequenceNumber,"timestamp":$timestampJson,""")
            append(""""type":$type,"title":$title,"payload":$payload$identityField$extra}""")
        }
    }

    private fun assertDecodeEventRejected(
        json: String,
        marker: String,
    ) {
        val bytes = json.encodeToByteArray()
        try {
            val error = assertThrows(SerializationException::class.java) { VaultMutableJsonCodec.decodeEvent(bytes) }
            assertNull(error.cause)
            assertFalse(error.toString().contains(marker))
        } finally {
            bytes.fill(0)
        }
    }
}
