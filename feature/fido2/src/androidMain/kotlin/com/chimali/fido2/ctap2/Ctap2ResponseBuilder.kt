package com.chimali.fido2.ctap2

import co.touchlab.kermit.Logger
import com.chimali.core.common.annotation.Req
import com.chimali.fido2.bluetooth.CTAPHID_CBOR
import com.chimali.fido2.bluetooth.CtapHidMessage
import com.chimali.fido2.bluetooth.HidReportParser
import com.chimali.fido2.data.crypto.CborCodec
import com.chimali.fido2.domain.model.AttestationObject
import com.chimali.fido2.domain.model.AttestationStatement
import com.chimali.fido2.domain.model.AuthenticatorData
import com.chimali.fido2.domain.model.PasskeyCredential
import com.chimali.fido2.domain.service.AuthenticatorInfo
import org.koin.core.annotation.Single

/** CTAP2 success status byte. */
internal const val CTAP2_OK: Byte = 0x00

/** CTAP2 status byte for malformed CBOR. */
internal const val CTAP2_ERR_INVALID_CBOR: Byte = 0x12.toByte()

/** CTAP2 status byte for a missing request parameter. */
internal const val CTAP2_ERR_MISSING_PARAMETER: Byte = 0x14.toByte()

/** CTAP2 status byte when no credential matches. */
internal const val CTAP2_ERR_NO_CREDENTIALS: Byte = 0x2E.toByte()

/** CTAP2 status byte when the operation is not allowed. */
internal const val CTAP2_ERR_NOT_ALLOWED: Byte = 0x36.toByte()

/** CTAP2 status byte for an unsupported algorithm. */
internal const val CTAP2_ERR_UNSUPPORTED_ALGO: Byte = 0x26.toByte()

/** CTAP2 status byte when the user denies the operation. */
internal const val CTAP2_ERR_OPERATION_DENIED: Byte = 0x27.toByte()

/** CTAP2 status byte when the credential store is full. */
internal const val CTAP2_ERR_KEY_STORE_FULL: Byte = 0x28.toByte()

/** CTAP2 status byte when the PIN is blocked. */
internal const val CTAP2_ERR_PIN_BLOCKED: Byte = 0x32.toByte()

/** CTAP2 status byte for an invalid PIN. */
internal const val CTAP2_ERR_PIN_INVALID: Byte = 0x31.toByte()

private const val CMD_CBOR_BARE = CTAPHID_CBOR and 0x7F // 0x10
private const val KEEPALIVE_STATUS_PROCESSING: Byte = 0x01
private const val FLAG_ATTESTED_CREDENTIAL_DATA = 0x40
private const val COUNTER_BYTES = 4
private const val CREDENTIAL_ID_LENGTH_BYTES = 2
private const val BYTE_MASK = 0xFF
private const val COUNTER_BYTE_MASK = 0xFFL
private const val BYTE_SHIFT_24 = 24
private const val BYTE_SHIFT_16 = 16
private const val BYTE_SHIFT_8 = 8

/**
 * Builds properly encoded CTAP2 response [CtapHidMessage]s and their corresponding
 * 62-byte HID report sequences.
 *
 * Each CTAP2 response consists of:
 *   - 1-byte CTAP2 status code
 *   - (Optional) CBOR-encoded response body (using the project's CborCodec)
 */
@Single
class Ctap2ResponseBuilder(
    private val cborCodec: CborCodec,
    private val hidReportParser: HidReportParser,
) {
    companion object {
        // Response keys (§6.1, §6.4)
        private const val KEY_FMT = "1"
        private const val KEY_AUTH_DATA = "2"
        private const val KEY_ATT_STMT = "3"
        private const val KEY_VERSIONS = "1"
        private const val KEY_EXTENSIONS = "2"
        private const val KEY_AAGUID = "3"
        private const val KEY_OPTIONS = "4"
        private const val KEY_MAX_MSG_SIZE = "5"
        private const val KEY_MAX_CRED_ID_LEN = "8"
        private const val KEY_TRANSPORTS = "9"
        private const val KEY_ALGORITHMS = "10"

        // Masks and radix
        private const val BYTE_MASK = 0xFF

        // Response defaults
        private const val MAX_MSG_SIZE = 1200L
        private const val MAX_CRED_ID_LEN = 255L
        private const val HEX_RADIX = 16
    }

    // ── MakeCredential response ───────────────────────────────────────────────

    /**
     * Encodes a successful `authenticatorMakeCredential` response for borrowed [cid] and
     * [attestation]. Returns owned HID report arrays; encoding failures propagate.
     * @param cid Borrowed channel identifier; caller retains ownership.
     * @param attestation Borrowed attestation data to encode.
     * @return Owned 62-byte HID reports containing CTAP2 success and CBOR data.
     */
    @Req("FR-HID-010", "FR-VAL-020")
    fun makeCredentialResponse(
        cid: ByteArray,
        attestation: AttestationObject,
    ): List<ByteArray> =
        withSerializedAuthenticatorData(attestation.authData) { authDataBytes ->
            // CTAP2 §6.1 integer keys: 1=fmt, 2=authData, 3=attStmt
            val responseMap: Map<String, Any> =
                mapOf(
                    KEY_FMT to attestation.fmt,
                    KEY_AUTH_DATA to authDataBytes,
                    KEY_ATT_STMT to serializeAttStmt(attestation.attStmt),
                )
            successCborPackets(cid, responseMap)
        }

    // ── GetInfo response ──────────────────────────────────────────────────────

    /** Builds unframed raw bytes for GetInfo response: status byte (0x00) + CBOR payload. */
    @Req("FR-BLE-080", "TR-BLE-030", "FR-HID-020", "FR-VAL-020")
    fun buildGetInfoRawPayload(
        info: AuthenticatorInfo,
        transport: String = "usb",
    ): ByteArray {
        val responseMap = buildGetInfoResponseMap(info, transport)
        val encoded = cborCodec.encodeToFido2Format(responseMap)
        return byteArrayOf(CTAP2_OK) + encoded
    }

    /** Builds the authenticatorGetInfo response map per CTAP2 §6.4. */
    @Req("FR-BLE-080", "TR-BLE-030", "FR-HID-020", "FR-VAL-020")
    fun buildGetInfoResponseMap(
        info: AuthenticatorInfo,
        transport: String = "usb",
    ): Map<String, Any> =
        mapOf(
            // versions — include FIDO_2_1 for CTAP2.1 clients
            KEY_VERSIONS to listOf("FIDO_2_0", "FIDO_2_1"),
            // extensions (FIDO2.1)
            // Do not advertise hmac-secret until CTAP key agreement, salt authentication,
            // and encrypted output are implemented end to end.
            KEY_EXTENSIONS to listOf("credProtect", "minPinLength"),
            // aaguid: raw ByteArray (16 bytes)
            KEY_AAGUID to info.aaguid,
            KEY_OPTIONS to
                // options
                mapOf(
                    "rk" to info.isResidentKeySupported,
                    "up" to true,
                    // device has internal UV (biometric)
                    "uv" to true,
                    // PIN capability advertised (FIDO2.1)
                    "clientPin" to true,
                    // credProtect extension supported (FIDO2.1)
                    "credProtect" to true,
                    // not platform-bound
                    "plat" to false,
                ),
            // maxMsgSize
            KEY_MAX_MSG_SIZE to MAX_MSG_SIZE,
            // maxCredentialIdLength
            KEY_MAX_CRED_ID_LEN to MAX_CRED_ID_LEN,
            // transports — Windows treats HID as USB-like
            KEY_TRANSPORTS to listOf(transport),
            KEY_ALGORITHMS to
                // algorithms
                listOf(
                    mapOf("alg" to PasskeyCredential.COSE_ES256.toLong(), "type" to "public-key"),
                    mapOf("alg" to PasskeyCredential.COSE_EDSA.toLong(), "type" to "public-key"),
                    mapOf("alg" to PasskeyCredential.COSE_ML_DSA_65.toLong(), "type" to "public-key"),
                ),
        )

    @Req("FR-HID-020", "FR-VAL-020")
    fun getInfoResponse(
        cid: ByteArray,
        info: AuthenticatorInfo,
    ): List<ByteArray> {
        val responseMap = buildGetInfoResponseMap(info, "usb")
        Logger.d {
            "getInfoResponse: versions=[FIDO_2_0,FIDO_2_1] " +
                "extensions=[credProtect,minPinLength] aaguid=${info.aaguid.size}bytes"
        }
        return successCborPackets(cid, responseMap)
    }

    // ── Error response ────────────────────────────────────────────────────────

    /**
     * Encodes a CTAP2 error response from borrowed [cid] and [statusCode].
     * Returns owned HID report arrays with a status byte and no body.
     * @param cid Borrowed channel identifier; caller retains ownership.
     * @param statusCode CTAP2 status byte to send.
     * @return Owned 62-byte HID reports containing the error status.
     */
    @Req("FR-HID-010", "FR-VAL-020")
    fun errorResponse(
        cid: ByteArray,
        statusCode: Byte,
    ): List<ByteArray> {
        val payload = byteArrayOf(statusCode)
        val msg = CtapHidMessage(cid, CMD_CBOR_BARE, payload)
        return hidReportParser.encodeResponse(msg)
    }

    /**
     * Encodes a CTAPHID-level error using borrowed [cid] and [errorCode].
     * Returns owned HID report arrays with the HID ERROR command.
     * @param cid Borrowed channel identifier; caller retains ownership.
     * @param errorCode CTAPHID transport error byte to send.
     * @return Owned 62-byte HID reports containing the transport error.
     */
    @Req("FR-HID-010", "FR-VAL-020")
    fun hidErrorResponse(
        cid: ByteArray,
        errorCode: Byte,
    ): List<ByteArray> {
        val msg = hidReportParser.buildErrorResponse(cid, errorCode)
        return hidReportParser.encodeResponse(msg)
    }

    // ── KeepAlive ─────────────────────────────────────────────────────────────

    /**
     * Sends a CTAPHID_KEEPALIVE packet to prevent host timeout.
     * Borrows [cid] and returns owned HID report arrays.
     * @param cid Borrowed channel identifier; caller retains ownership.
     * @param status 0x01 = processing, 0x02 = upneeded (waiting for user presence)
     * @return Owned 62-byte HID reports containing the progress status.
     */
    @Req("FR-HID-010", "FR-VAL-020")
    fun keepAliveResponse(
        cid: ByteArray,
        status: Byte = KEEPALIVE_STATUS_PROCESSING,
    ): List<ByteArray> {
        val msg = hidReportParser.buildKeepAliveResponse(cid, status)
        return hidReportParser.encodeResponse(msg)
    }

    // ── Internal helpers ──────────────────────────────────────────────────────

    private fun successCborPackets(
        cid: ByteArray,
        responseMap: Map<String, Any>,
    ): List<ByteArray> {
        var encoded: ByteArray? = null
        return try {
            encoded = cborCodec.encodeToFido2Format(responseMap)
            withCtapSuccessStatus(requireNotNull(encoded)) { payload ->
                val msg = CtapHidMessage(cid, CMD_CBOR_BARE, payload)
                hidReportParser.encodeResponse(msg)
            }
        } finally {
            encoded?.fill(0)
        }
    }

    /**
     * Serialises [AttestationStatement] to a map.
     */
    private fun serializeAttStmt(attStmt: AttestationStatement): Map<String, Any> {
        if (attStmt.fmt == "none") return emptyMap()

        val map = mutableMapOf<String, Any>()
        if (attStmt.fmt == "packed") {
            map["alg"] = attStmt.alg
            // In packed format, the signature is stored in attCert in our domain model
            attStmt.attCert?.let { map["sig"] = it }
            attStmt.x5c?.let { map["x5c"] = it }
        } else {
            // Future formats (fido-u2f, android-key) can be added here
            attStmt.attCert?.let { map["sig"] = it }
        }
        return map
    }

    /**
     * Provides a human-readable CTAP2 status description for logging.
     * @param code Status byte to describe.
     * @return Known label or an unknown label retaining the hexadecimal value.
     */
    @Req("FR-HID-010", "FR-VAL-020")
    fun statusDescription(code: Byte): String =
        when (code) {
            CTAP2_OK -> "CTAP2_OK"
            CTAP2_ERR_INVALID_CBOR -> "CTAP2_ERR_INVALID_CBOR (0x12)"
            CTAP2_ERR_MISSING_PARAMETER -> "CTAP2_ERR_MISSING_PARAMETER (0x14)"
            CTAP2_ERR_NO_CREDENTIALS -> "CTAP2_ERR_NO_CREDENTIALS (0x2E)"
            CTAP2_ERR_NOT_ALLOWED -> "CTAP2_ERR_NOT_ALLOWED (0x36)"
            CTAP2_ERR_UNSUPPORTED_ALGO -> "CTAP2_ERR_UNSUPPORTED_ALGORITHM (0x26)"
            CTAP2_ERR_OPERATION_DENIED -> "CTAP2_ERR_OPERATION_DENIED (0x27)"
            CTAP2_ERR_KEY_STORE_FULL -> "CTAP2_ERR_KEY_STORE_FULL (0x28)"
            CTAP2_ERR_PIN_BLOCKED -> "CTAP2_ERR_PIN_BLOCKED (0x32)"
            CTAP2_ERR_PIN_INVALID -> "CTAP2_ERR_PIN_INVALID (0x31)"
            else -> "UNKNOWN (0x${code.toInt().and(BYTE_MASK).toString(HEX_RADIX).uppercase()})"
        }
}

/** Supplies serialized authenticator data for one operation and erases it on every exit. */
internal fun <T> withSerializedAuthenticatorData(
    authData: AuthenticatorData,
    block: (ByteArray) -> T,
): T {
    val serialized = serializeAuthenticatorData(authData)
    return try {
        block(serialized)
    } finally {
        serialized.fill(0)
    }
}

/** Serializes authenticator data into one exact-size application-owned array. */
private fun serializeAuthenticatorData(authData: AuthenticatorData): ByteArray {
    val includeAttestedData =
        authData.flags.isNotEmpty() && (authData.flags[0].toInt() and FLAG_ATTESTED_CREDENTIAL_DATA) != 0
    var size = Math.addExact(Math.addExact(authData.rpIdHash.size, authData.flags.size), COUNTER_BYTES)
    if (includeAttestedData) {
        size = Math.addExact(size, authData.aaguid.size)
        size = Math.addExact(size, CREDENTIAL_ID_LENGTH_BYTES)
        size = Math.addExact(size, authData.credentialId.size)
        size = Math.addExact(size, authData.publicKey.size)
    }

    val output = ByteArray(size)
    var offset = 0
    var transferred = false
    try {
        authData.rpIdHash.copyInto(output, offset)
        offset += authData.rpIdHash.size
        authData.flags.copyInto(output, offset)
        offset += authData.flags.size
        val counter = authData.counter
        output[offset++] = ((counter shr BYTE_SHIFT_24) and COUNTER_BYTE_MASK).toByte()
        output[offset++] = ((counter shr BYTE_SHIFT_16) and COUNTER_BYTE_MASK).toByte()
        output[offset++] = ((counter shr BYTE_SHIFT_8) and COUNTER_BYTE_MASK).toByte()
        output[offset++] = (counter and COUNTER_BYTE_MASK).toByte()
        if (includeAttestedData) {
            authData.aaguid.copyInto(output, offset)
            offset += authData.aaguid.size
            val credentialIdLength = authData.credentialId.size
            output[offset++] = ((credentialIdLength shr BYTE_SHIFT_8) and BYTE_MASK).toByte()
            output[offset++] = (credentialIdLength and BYTE_MASK).toByte()
            authData.credentialId.copyInto(output, offset)
            offset += authData.credentialId.size
            authData.publicKey.copyInto(output, offset)
        }
        transferred = true
        return output
    } finally {
        if (!transferred) output.fill(0)
    }
}

/** Adds the CTAP success status for HID encoding and erases the temporary payload on return. */
internal fun <T> withCtapSuccessStatus(
    encodedBody: ByteArray,
    block: (ByteArray) -> T,
): T {
    val payload = ByteArray(Math.addExact(encodedBody.size, 1))
    payload[0] = CTAP2_OK
    encodedBody.copyInto(payload, 1)
    return try {
        block(payload)
    } finally {
        payload.fill(0)
    }
}
