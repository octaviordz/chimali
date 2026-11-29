# CredentialRepository sign-count SQL failure through configured diagnostics — candidate 3b

- Date: 2026-11-23.
- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`, SHA-256 `789B70CB0E5A6573BDF6CF5FDB14D2AF9A76B0B7836502F6B3A4A102FE4A627C`.
- Diagnostic APK SHA-256: `531E83C7CCF93313F9785F189FD675F626590CB01D3B3BD844B9B3ED8806B30B`; instrumentation APK SHA-256: `A7315F9CA26FE1DD72ED4D14A9BC4409D83F20C7ACE5B924B09D27C7D059C3BD`.
- Method: the same candidate-bound instrumentation fixture uses an in-memory SQLDelight database and drops only the probe's `passkey_credential` table, then calls `CredentialRepositoryImpl.getSignCount` with a synthetic credential ID. It asserts a `DatabaseError`, the fixed signing-counter failure diagnostic in both the configured private file and process Logcat, and the encoded credential ID absent from both destinations. No app database or real credential is accessed.
- Build: `.\gradlew.bat :app:packageDiagnosticDebugAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticDebug` succeeded after the probe addition.
- Device runs: the combined `CredentialRepositoryReadDiagnosticT122ProbeTest` passed 1/1 per cohort on physical Xiaomi Mi A2 / Android 10 / API 29 and API 35 AOSP emulator. The sign-count warning was observed on each device.
- Android's separate SQLiteLog emitted the fixed query structure `SELECT sign_count FROM passkey_credential WHERE id = ?`; the supplied credential ID was not present. This is a platform diagnostic outside Chimali's configured Kermit writer and is limited to these Android builds.
- Scope: the sign-count SQL-failure branch only, debug/test configured writers, API 29 and API 35. Other `CredentialRepositoryImpl` logger branches, release/rotation/fallback, provider retention and other platform versions remain UnVerified. T122 remains open. The companion credential-read report records the other two branches exercised by the same probe.
