package com.chimali.fido2.data.crypto

import com.chimali.core.common.annotation.Req
import com.chimali.core.domain.valueobject.CredentialId
import com.chimali.fido2.domain.model.GetAssertionOptions
import org.koin.core.annotation.Single

/**
 * Produces assertion extension data only when its CTAP security protocol is implemented.
 *
 * Chimali currently does not implement the CTAP `hmac-secret` key-agreement,
 * salt-authentication, and encrypted-output exchange. Returning locally derived
 * values for peer-provided salts would expose extension output outside that protocol,
 * so requests are ignored and `hmac-secret` is not advertised in GetInfo.
 *
 * Keep this seam so a complete protocol implementation can be added with dedicated
 * interoperability tests. Until then it must fail closed.
 */
@Single
class AssertionExtensionOutputProvider {
    companion object {
        const val EXTENSION_KEY = "hmac-secret"
    }

    @Req("NFR-SEC-041", "TR-AUTH-031")
    @Suppress(
        "UNUSED_PARAMETER",
        "FunctionOnlyReturningConstant", // Unsupported output must remain null until protocol support exists.
    )
    suspend fun encode(
        options: GetAssertionOptions,
        credentialId: CredentialId,
    ): ByteArray? = null
}
