package com.chimali.fido2.data.database

/**
 * Schema-level maintenance operation: removes all logical rows owned by the FIDO database in one transaction.
 *
 * This helper has no production caller. It is not the authenticator-reset path: reset removes active
 * credentials and relying-party/consent metadata, while historical events and unrelated database domains
 * have separate lifecycle semantics. Do not wire this into reset without an explicit product requirement
 * that all seven tables share that lifecycle.
 *
 * This does not promise physical SQLite page, WAL, filesystem, or backup erasure.
 */
fun Fido2Database.clearAllData() {
    transaction {
        fido2DatabaseQueries.clear_passkey_credentials()
        fido2DatabaseQueries.clear_user_consent_records()
        fido2DatabaseQueries.clear_relying_parties()
        fido2DatabaseQueries.clear_bluetooth_hid_sessions()
        fido2DatabaseQueries.clear_event_store()
        fido2DatabaseQueries.clear_snapshot_store()
        fido2DatabaseQueries.clear_paired_devices()
    }
}
