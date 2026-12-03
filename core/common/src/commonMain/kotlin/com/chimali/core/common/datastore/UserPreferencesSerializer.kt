package com.chimali.core.common.datastore

import androidx.datastore.core.CorruptionException
import androidx.datastore.core.okio.OkioSerializer
import kotlinx.serialization.ExperimentalSerializationApi
import kotlinx.serialization.protobuf.ProtoBuf
import okio.BufferedSink
import okio.BufferedSource

@OptIn(ExperimentalSerializationApi::class)
object UserPreferencesSerializer : OkioSerializer<UserPreferences> {
    override val defaultValue: UserPreferences = UserPreferences()

    override suspend fun readFrom(source: BufferedSource): UserPreferences {
        try {
            val bytes = source.readByteArray()
            return withClearedBytes(bytes) { serialized ->
                if (serialized.isEmpty()) {
                    defaultValue
                } else {
                    ProtoBuf.decodeFromByteArray(UserPreferences.serializer(), serialized)
                }
            }
        } catch (_: kotlinx.serialization.SerializationException) {
            throw CorruptionException("Cannot read proto.", null)
        } catch (_: okio.IOException) {
            throw CorruptionException("Cannot read proto.", null)
        }
    }

    override suspend fun writeTo(
        t: UserPreferences,
        sink: BufferedSink,
    ) {
        val bytes = ProtoBuf.encodeToByteArray(UserPreferences.serializer(), t)
        withClearedBytes(bytes) { serialized -> sink.write(serialized) }
    }
}

/** Runs [block] with a temporary byte array and erases that array on every exit path. */
internal inline fun <T> withClearedBytes(
    bytes: ByteArray,
    block: (ByteArray) -> T,
): T =
    try {
        block(bytes)
    } finally {
        bytes.fill(0)
    }
