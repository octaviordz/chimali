# PairedDeviceRepositoryImpl diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/PairedDeviceRepositoryImpl.kt`.
- Source SHA-256: `d27c2893ceabac4b3d20f8f29a4664cb4e7ad9b4081c66f91ed1ac4a4ee5c196`.
- Candidate comparison: source matches the frozen candidate path byte-for-byte. Inspected all three Kermit error call sites and their DAO catch boundaries.
- Review type: implementer static source trace, not independent acceptance or runtime evidence.

## Source findings

`saveDevice`, `updateAlias`, and `deleteDevice` each catch `android.database.SQLException`, then log a fixed message: `Failed to save paired device`, `Failed to update paired device alias`, or `Failed to delete paired device`. None forwards the caught exception, SQL text, failure message, or a device field to the logger. MAC address, name, device class, and alias are used as DAO inputs, but do not enter the Kermit log expressions. Returned `DatabaseError` values also use fixed messages. No direct Android `Log` or `System.err` sink is present in this source.

## Configured output evidence and limits

`evidence/t122-paired-device-repository-configured-api29-api35-candidate-3b349c-20261123.md` reports all three SQL exception branches through the initialized private writer and process Logcat on physical Mi A2/API 29 and API 35 AOSP emulator. The probes used an in-memory database with only the probe table dropped and report synthetic address/name/alias markers absent from Chimali's configured outputs. Android's separate `SQLiteLog` emitted generic schema/query diagnostics; selected API 35 query output used bind placeholders and contained no supplied device markers. The probe's first draft incorrectly expected all generic `no such table` text to be absent; that assertion was corrected after observing Android-owned SQLite diagnostics, and the corrected test records the framework output separately.

Other exception types, production signing/mappings, release/current/rotated/fallback routes, DAO/provider retention, all SQL shapes, encoded marker forms, and non-AOSP Android behavior remain unverified. This report does not generalize the selected SQLite excerpts to all Android/OEM framework logging and does not close T122.
