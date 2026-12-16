package com.chimali.fido2.data.database

/**
 * Removes all logical rows owned by the FIDO database in one transaction.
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
