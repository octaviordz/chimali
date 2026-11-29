# T122 CredentialRepository diagnosticRelease aggregate failures — API 29 limited pass — 2026-11-24

## Candidate and scope

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`; candidate SHA-256 `789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c`.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- Target: non-debuggable `com.chimali.diagnosticrelease`, built from candidate source. Instrumentation: `com.chimali.diagnosticrelease.test`.
- This follow-up uses a temporary broad test-only R8 keep seam to keep application and SQLDelight signatures linkable across the separately built test APK. It is not production R8 mapping/signing evidence and does not establish behavior for the candidate's ordinary release shrink configuration.

## Probe and result

The real `CredentialRepositoryImpl` aggregate event failures and selected in-memory SQL failures were exercised with a synthetic `IOException` marker and a dropped in-memory table. Instrumentation passed 1/1. It asserted fixed Outcome wording and absence of the marker; the app's private crash file held the fixed diagnostic records without the marker. The configured `Fido2` Logcat destination also emitted the fixed records in this non-debuggable diagnosticRelease target; the marker was absent. The test recorded `target_debuggable=false`.

The PID-scoped `SQLiteLog` capture contained eight generic missing-table/SQL-syntax lines. The synthetic marker and its uppercase-hex form were absent. These are platform SQLite messages and are not attributed to the configured Kermit writer.

The run establishes only the named aggregate event and SQL failure branches for this device/build harness. It does not cover other repository branches, other Android/OEM versions, release rotation/fallback for this repository path, provider/native retention, or iOS. The broad keep seam means no production shrinker conclusion is drawn. This report narrows the earlier probe limitation: linkage was achieved for a limited observation, while standard production-like minification remains UnVerified. T122 remains open.

## Retained artifacts

The `candidate-3b-t122-credential-repo-diagnosticrelease-api29-20261124` folder contains device/build facts, the manual instrumentation result, sanitized private-writer/Logcat/SQLiteLog observations, exact probe source, and the temporary keep-rule seam. App APK SHA-256: `B3D1C6403A6DFD771682D8DF30EE2C93DB94B2DBB180D07BAFB3BF20ACB176F0`; instrumentation APK SHA-256: `4FFB06BC21FFCEA4E953460F0A322797A8F37AFA69D8DF15D88B7E5A630CC7ED`. These are diagnostic probe artifacts, not candidate release binaries.

The earlier failed-linkage report remains valid for its attempts; this limited pass does not invalidate its recorded failures. The isolated target and test packages must be removed after evidence capture.
