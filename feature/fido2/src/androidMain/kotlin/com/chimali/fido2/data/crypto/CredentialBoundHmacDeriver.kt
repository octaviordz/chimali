package com.chimali.fido2.data.crypto

import co.touchlab.kermit.Logger
import com.chimali.core.common.annotation.Req
import com.chimali.core.security.api.MasterSeedProvider
import javax.crypto.Mac
import javax.crypto.spec.SecretKeySpec
import org.koin.core.annotation.Single

/**
 * Internal credential-bound HMAC derivation primitive used by [PrfKeyDerivation].
 *
 * This is **not** a CTAP2 `hmac-secret` protocol implementation. It does not perform
 * key agreement, authenticate or decrypt peer-provided `saltEnc`, or encrypt protocol
 * output. Its result must not be serialized as a CTAP `hmac-secret` response. The
 * CTAP-facing [AssertionExtensionOutputProvider] deliberately returns no output until
 * that complete protocol is implemented.
 *
 * For local derivation, this class computes `credSecret = HMAC-SHA-256(masterSeed,
 * "hmac-secret" || credentialId)` and then HMACs caller-provided salt bytes with that
 * credential-bound secret. Input salt remains caller-owned; returned output is a new
 * caller-owned buffer. Internal mutable working arrays are cleared in `finally` blocks.
 * JCA/provider-internal key copies and post-operation heap roots are not covered by that
 * source-level cleanup claim.
 */
@Single
class CredentialBoundHmacDeriver(
    private val masterSeedProvider: MasterSeedProvider,
) {
    companion object {
        private const val SALT_SIZE = 32
        private val DOMAIN_SEPARATOR = "hmac-secret".toByteArray(Charsets.UTF_8)
    }

    /**
     * Derives one local credential-bound HMAC output for PRF key derivation.
     *
     * The salt is a caller-owned 32-byte input. This function neither mutates it nor processes
     * a decoded CTAP request. CTAP request/response support is intentionally implemented through
     * the separate fail-closed [AssertionExtensionOutputProvider] seam.
     *
     * @param credentialId  The credential ID string used to derive the per-credential secret.
     * @param salt Borrowed 32-byte salt; it remains caller-owned and unchanged.
     * @return A new HMAC output buffer owned by the caller, or null when derivation is unavailable.
     */
    @Req("NFR-SEC-041", "TR-AUTH-031")
    suspend fun derive(
        credentialId: String,
        salt: ByteArray,
    ): ByteArray? {
        require(salt.size == SALT_SIZE) { "PRF salt must be exactly $SALT_SIZE bytes" }

        var sessionOutput: ByteArray? = null
        var resultTransferred = false
        return try {
            val result =
                masterSeedProvider.withSessionOwner { _ ->
                    val rootPrk = masterSeedProvider.getMasterSeed() ?: return@withSessionOwner null
                    try {
                        val credentialBytes = credentialId.toByteArray(Charsets.UTF_8)
                        var credentialInput: ByteArray? = null
                        var credentialSecret: ByteArray? = null
                        try {
                            credentialInput = DOMAIN_SEPARATOR + credentialBytes
                            val secret = hmacSha256(rootPrk, requireNotNull(credentialInput))
                            credentialSecret = secret
                            val output = ByteArray(SALT_SIZE)
                            var completed = false
                            try {
                                val saltCopy = salt.copyOf()
                                var saltOutput: ByteArray? = null
                                try {
                                    saltOutput = hmacSha256(secret, saltCopy)
                                    saltOutput.copyInto(output)
                                } finally {
                                    saltCopy.fill(0)
                                    saltOutput?.fill(0)
                                }
                                Logger.d { "credential-bound PRF output derived (${output.size} bytes)" }
                                completed = true
                                // Keep an outer owner reference in case withSessionOwner's
                                // cancellation check discards this completed callback result.
                                sessionOutput = output
                                output
                            } finally {
                                if (!completed) output.fill(0)
                            }
                        } finally {
                            credentialBytes.fill(0)
                            credentialInput?.fill(0)
                            credentialSecret?.fill(0)
                        }
                    } finally {
                        rootPrk.fill(0)
                    }
                }
            resultTransferred = true
            result
        } catch (_: java.security.GeneralSecurityException) {
            Logger.e { "credential-bound PRF derivation failed" }
            null
        } finally {
            if (!resultTransferred) sessionOutput?.fill(0)
        }
    }

    /** Computes HMAC-SHA-256(key, data). */

    private fun hmacSha256(
        key: ByteArray,
        data: ByteArray,
    ): ByteArray {
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(SecretKeySpec(key, "HmacSHA256"))
        return mac.doFinal(data)
    }
}
