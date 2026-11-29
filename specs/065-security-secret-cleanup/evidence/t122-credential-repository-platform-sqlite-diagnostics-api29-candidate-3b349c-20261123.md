# T122 CredentialRepository platform SQLite diagnostics — API 29 — 2026-11-23

## Scope and candidate

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`; candidate SHA-256 `789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c`.
- Probe source: `candidate-3b-t122-credential-repo-sqlite-platform-api29-20261123/probe-source.kt`; SHA-256 `acacc1cebaFaba658cb2c7727024b3df3501e9cf801150b7d5da2a6790f70a72`. It is byte-identical to the API 35 probe source.

## Procedure and result

Built `:app:assembleDiagnosticDebug :app:packageDiagnosticDebugAndroidTest` and ran the isolated `CredentialRepositoryAggregateFailureConfiguredT122ProbeTest` from the clean candidate worktree on the physical Xiaomi Mi A2, serial `2ac6876` (Android 10 / API 29). The instrumentation passed 1/1. The test used an in-memory SQLDelight database, synthetic aggregate exceptions, and synthetic missing-table failures; no persistent app database or normal `com.chimali` package was touched.

The test asserted that the configured private writer and process Logcat contained fixed diagnostic messages without the synthetic marker. It also captured `SQLiteLog:E` lines scoped to the instrumentation PID and asserted that neither the marker nor its uppercase hexadecimal encoding appeared. Nine SQLite platform lines were retained: generic `no such table` errors for `passkey_credential` and `relying_party`, plus one generic SQL syntax error. The capture did not include bound values or the synthetic marker. Temporary diagnostic packages were absent after the Gradle task. No log buffers were cleared.

This extends the selected platform-output probe to a physical API 29 Xiaomi device. It complements the API 35 AOSP run, but does not establish OEM-wide behavior or cover every repository query, failure branch, release route, crash-file rotation/fallback, provider/native retention, or iOS output. The SQLite messages originate from Android's platform logger rather than the app's Kermit writer. T122 remains open.

## Reproducibility artifacts

- Device/run facts: `candidate-3b-t122-credential-repo-sqlite-platform-api29-20261123/device-and-run-facts.txt`
- JUnit XML: `candidate-3b-t122-credential-repo-sqlite-platform-api29-20261123/TEST-Mi-A2-API29.xml`
- PID-scoped sanitized SQLite excerpt: `candidate-3b-t122-credential-repo-sqlite-platform-api29-20261123/sqlitelog-pid-scoped-excerpt.txt`
- Exact instrumentation source: `candidate-3b-t122-credential-repo-sqlite-platform-api29-20261123/probe-source.kt`
- App APK SHA-256: `6f66442bcc02759aa6c73fde74513c44b7c53747d269d2b8fa2bacf089fdb752`
- Instrumentation APK SHA-256: `d056409ccf5f2da27061d1438d48064c1cf2ca9bdad127eadf006fa6f257bc9e`
- Test source SHA-256: `acacc1cebaFaba658cb2c7727024b3df3501e9cf801150b7d5da2a6790f70a72`
