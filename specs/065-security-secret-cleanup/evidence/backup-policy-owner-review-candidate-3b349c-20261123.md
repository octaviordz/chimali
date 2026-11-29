# Candidate 3b Android backup-policy owner review — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Scope: `U-APP-BACKUP-RULES-001` and `U-APP-DATA-EXTRACTION-RULES-001`.
- Candidate source review: the full-backup rules exclude the complete `root`, `file`, `database`, `sharedpref`, `external`, `device_root`, `device_file`, `device_database` and `device_sharedpref` domains. The Android 12+ data-extraction rules repeat those exclusions for both `cloud-backup` and `device-transfer`. The application manifest binds both resources to the app backup configuration.
- Ownership/outcomes: these XML resources hold static platform policy; they do not acquire or own a mutable secret buffer, perform logging, or transfer an application payload. Buffer success/failure/cancellation/caller-disposal and UI text-boundary events therefore do not apply to these resource owners. The applicable platform operation is backup or device transfer under Android framework control.
- Limits: source XML and manifest linkage do not establish that each Android/OEM version applies the rules as intended, prove backup/restore runtime behavior, inspect every external platform path, or establish erasure from backups. Those runtime and platform-retention outcomes remain Unverified. This scoped source-policy reconciliation is not a general claim that sensitive data is absent from backups.

## Frozen candidate source hashes

| Path | SHA-256 |
|---|---|
| `app/src/main/res/xml/backup_rules.xml` | `865CAE97840E81B9950D70457A05C5C1125A68364B0A83F44CD3DAA030BC7E96` |
| `app/src/main/res/xml/data_extraction_rules.xml` | `CB029B35DB0E976C087100424E16E14A6256B46962398887520E51508C3B5842` |

## Manifest binding

The exact candidate `app/src/main/AndroidManifest.xml` binds `android:fullBackupContent="@xml/backup_rules"` and `android:dataExtractionRules="@xml/data_extraction_rules"`. Source hashes and manifest linkage were checked against the clean detached candidate checkout. No device/runtime test was performed for this static-policy review.
