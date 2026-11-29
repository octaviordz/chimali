# T122 BLE notification writer host diagnostic probe — candidate 3b

- Date: 2026-11-26
- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`
- Candidate product source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleNotificationWriter.kt` (SHA-256 `2F3B4C21CFA5C8675E12A700C128C0DA99D3F4FE0EF2C5641695148FF79F5996`)
- Procedure: a temporary test-only host probe captured actual Kermit messages using `CapturedDiagnostics`, drove each of the eight writer Logger branches with synthetic inputs, asserted the fixed message fragments, and checked packet/callback marker absence.
- Result: `:feature:fido2:testAndroidHostTest --tests=*BleNotificationWriterDiagnosticPrivacyT122Test*` passed 1/1.
- Retained test source, sanitized JUnit XML, assertion summary, build facts and SHA-256 manifest are in `evidence/candidate-3b-t122-ble-notification-writer-host-20261126/`.

This host probe is supplementary. It does not verify Android's configured private or Logcat destinations, release/R8 behavior, production signing, real GATT delivery, crash-file rotation or fallback. Existing physical API 29/API 35 configured-output evidence remains the stronger destination evidence for the branches covered there. T122 remains open.
