package com.chimali.core.domain.valueobject

import com.chimali.core.common.annotation.Req
import kotlin.io.encoding.Base64
import kotlin.io.encoding.ExperimentalEncodingApi
import kotlin.jvm.JvmInline
import kotlinx.serialization.Serializable

/**
 * Platform-agnostic secure random generation.
 */
@Req("NFR-SEC-041", "TR-AUTH-031")
internal expect fun generateSecureRandomBytes(size: Int): ByteArray

/**
 * Typed representation of a FIDO2 credential identifier.
 *
 * Wraps the [encoded] Base64URL-safe string representation of a credential ID.
 *
 * ## Construction
 * - New credentials: use [CredentialId.generate] to create a fresh random ID.
 * - Existing credentials (loaded from DB as a string): use [CredentialId.fromEncoded].
 */
@OptIn(ExperimentalEncodingApi::class)
@Serializable
@JvmInline
value class CredentialId private constructor(
    /** Base64URL-safe, no-padding string encoding of the identifier. */
    val encoded: String,
) {
    init {
        validateCanonicalEncoding(encoded)
    }

    /** Canonical unpadded Base64URL form. */
    val normalized: String get() = encoded

    /**
     * Decodes the credential id to a byte array.
     * @return ByteArray representation of the credential id.
     */
    @Req("NFR-SEC-041")
    fun toByteArray(): ByteArray = Base64.UrlSafe.withPadding(Base64.PaddingOption.ABSENT).decode(encoded)

    /** Returns a fixed diagnostic form without disclosing the encoded credential identifier. */
    @Req("NFR-SEC-041", "TR-AUTH-031")
    override fun toString(): String = "CredentialId([redacted])"

    companion object {
        /** Default generated credential identifier length in bytes. */
        const val CREDENTIAL_ID_SIZE_BYTES = 32

        /** Smallest supported decoded credential identifier length in bytes. */
        const val MIN_CREDENTIAL_ID_BYTES = 16

        /** Largest supported decoded credential identifier length in bytes. */
        const val MAX_CREDENTIAL_ID_BYTES = 1023

        /**
         * Generates a new random CredentialId.
         */
        @Req("NFR-SEC-041", "TR-AUTH-031")
        fun generate(): CredentialId {
            val bytes = generateSecureRandomBytes(CREDENTIAL_ID_SIZE_BYTES)
            return try {
                fromByteArray(bytes)
            } finally {
                bytes.fill(0)
            }
        }

        /**
         * Reconstructs a [CredentialId] from a previously-stored byte array.
         */
        @Req("NFR-SEC-041")
        fun fromByteArray(bytes: ByteArray): CredentialId {
            require(bytes.size in MIN_CREDENTIAL_ID_BYTES..MAX_CREDENTIAL_ID_BYTES) {
                "Credential ID must be between $MIN_CREDENTIAL_ID_BYTES " +
                    "and $MAX_CREDENTIAL_ID_BYTES bytes, got ${bytes.size}"
            }
            return CredentialId(encodeCanonical(bytes))
        }

        /**
         * Reconstructs a [CredentialId] from a previously-stored encoded string.
         */
        @Req("NFR-SEC-041")
        fun fromEncoded(encoded: String): CredentialId =
            withDecodedBytes(encoded) { decoded -> CredentialId(encodeCanonical(decoded)) }

        /** Borrows decoded bytes only for [action] and always erases the temporary representation. */
        @Req("NFR-SEC-041", "TR-AUTH-031")
        internal fun <T> withDecodedBytes(
            encoded: String,
            action: (ByteArray) -> T,
        ): T {
            val decoded = decodeAndValidate(encoded)
            return try {
                action(decoded)
            } finally {
                decoded.fill(0)
            }
        }

        // Decoder messages can contain input-derived details; expose only fixed validation text.
        @Suppress("SwallowedException")
        private fun decodeAndValidate(encoded: String): ByteArray {
            require(encoded.isNotBlank()) { "CredentialId cannot be empty" }
            val decoded =
                try {
                    Base64.UrlSafe.withPadding(Base64.PaddingOption.PRESENT_OPTIONAL).decode(encoded)
                } catch (_: IllegalArgumentException) {
                    throw IllegalArgumentException("CredentialId must be valid Base64URL")
                }
            var transferred = false
            try {
                require(decoded.size in MIN_CREDENTIAL_ID_BYTES..MAX_CREDENTIAL_ID_BYTES) {
                    "Credential ID must be between $MIN_CREDENTIAL_ID_BYTES " +
                        "and $MAX_CREDENTIAL_ID_BYTES bytes, got ${decoded.size}"
                }
                return decoded.also { transferred = true }
            } finally {
                if (!transferred) decoded.fill(0)
            }
        }

        private fun encodeCanonical(bytes: ByteArray): String =
            Base64.UrlSafe.withPadding(Base64.PaddingOption.ABSENT).encode(bytes)

        /**
         * Validates the canonical unpadded Base64URL shape without decoding another credential-ID
         * byte array. Factory methods already encode or validate the payload; decoding here would
         * create a temporary raw-ID owner solely to prove canonical form again.
         */
        private fun validateCanonicalEncoding(encoded: String) {
            require(encoded.isNotBlank()) { "CredentialId cannot be empty" }
            require('=' !in encoded) { "CredentialId must use canonical unpadded Base64URL" }

            val remainder = encoded.length % BASE64URL_QUARTET_SIZE
            require(remainder != BASE64URL_INVALID_REMAINDER) { "CredentialId must be valid Base64URL" }
            require(encoded.all { base64UrlValue(it) >= BASE64URL_MIN_VALUE }) {
                "CredentialId must be valid Base64URL"
            }

            val decodedSize =
                (encoded.length / BASE64URL_QUARTET_SIZE) * BASE64URL_BYTES_PER_QUARTET +
                    when (remainder) {
                        BASE64URL_ZERO_REMAINDER -> BASE64URL_ZERO_REMAINDER_BYTES
                        BASE64URL_ONE_BYTE_REMAINDER -> BASE64URL_ONE_BYTE_DECODED_BYTES
                        else -> BASE64URL_TWO_BYTE_DECODED_BYTES
                    }
            require(decodedSize in MIN_CREDENTIAL_ID_BYTES..MAX_CREDENTIAL_ID_BYTES) {
                "Credential ID must be between $MIN_CREDENTIAL_ID_BYTES and " +
                    "$MAX_CREDENTIAL_ID_BYTES bytes, got $decodedSize"
            }

            val finalValue = base64UrlValue(encoded.last())
            when (remainder) {
                BASE64URL_ONE_BYTE_REMAINDER ->
                    require(finalValue and BASE64URL_UNUSED_FOUR_BITS_MASK == 0) {
                        "CredentialId must use canonical unpadded Base64URL"
                    }

                BASE64URL_TWO_BYTE_REMAINDER ->
                    require(finalValue and BASE64URL_UNUSED_TWO_BITS_MASK == 0) {
                        "CredentialId must use canonical unpadded Base64URL"
                    }
            }
        }

        private fun base64UrlValue(character: Char): Int =
            when (character) {
                in 'A'..'Z' -> character.code - 'A'.code
                in 'a'..'z' -> character.code - 'a'.code + BASE64URL_LOWERCASE_OFFSET
                in '0'..'9' -> character.code - '0'.code + BASE64URL_DIGIT_OFFSET
                '-' -> BASE64URL_URLSAFE_PLUS_VALUE
                '_' -> BASE64URL_URLSAFE_SLASH_VALUE
                else -> -1
            }

        private const val BASE64URL_QUARTET_SIZE = 4
        private const val BASE64URL_BYTES_PER_QUARTET = 3
        private const val BASE64URL_INVALID_REMAINDER = 1
        private const val BASE64URL_ZERO_REMAINDER = 0
        private const val BASE64URL_ONE_BYTE_REMAINDER = 2
        private const val BASE64URL_TWO_BYTE_REMAINDER = 3
        private const val BASE64URL_ZERO_REMAINDER_BYTES = 0
        private const val BASE64URL_ONE_BYTE_DECODED_BYTES = 1
        private const val BASE64URL_TWO_BYTE_DECODED_BYTES = 2
        private const val BASE64URL_MIN_VALUE = 0
        private const val BASE64URL_LOWERCASE_OFFSET = 26
        private const val BASE64URL_DIGIT_OFFSET = 52
        private const val BASE64URL_URLSAFE_PLUS_VALUE = 62
        private const val BASE64URL_URLSAFE_SLASH_VALUE = 63
        private const val BASE64URL_UNUSED_FOUR_BITS_MASK = 0x0F
        private const val BASE64URL_UNUSED_TWO_BITS_MASK = 0x03
    }
}
