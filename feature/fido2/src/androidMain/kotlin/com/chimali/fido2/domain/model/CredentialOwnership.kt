package com.chimali.fido2.domain.model

/** Retains a credential only after the destination batch accepts ownership. */
internal fun MutableList<PasskeyCredential>.admitCredential(
    credential: PasskeyCredential,
    admit: () -> Boolean = { add(credential) },
) {
    var admitted = false
    try {
        check(admit()) { "Credential batch admission failed" }
        admitted = true
    } finally {
        if (!admitted) credential.eraseSensitiveText()
    }
}
