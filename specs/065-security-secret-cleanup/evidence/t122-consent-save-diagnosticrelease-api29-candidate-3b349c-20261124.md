# T122 consent-save configured diagnostic — candidate 3b, API 29

## Candidate and procedure

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Physical device: Xiaomi Mi A2, Android 10 / API 29 (serial `2ac6876`). No ASUS device was used.
- Command: `.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.CredentialRepositoryConsentReleaseT122ProbeTest' --console=plain --no-daemon` with `ANDROID_SERIAL=2ac6876`.
- Gradle completed successfully in 7m 2s. JUnit XML records 1 test, 0 failures, 0 errors, 0 skipped.
- The diagnosticRelease target was asserted non-debuggable by the test and used R8 minification. Temporary test-only keep rules preserved the direct probe dependencies. This is development-signed diagnostic evidence, not production mapping or signing evidence.

## Observed branch

A test-owned SQLDelight `SqlDriver` proxy accepted the `INSERT INTO user_consent_record` operation, verified the synthetic marker was not part of the SQL, and raised `android.database.SQLException` containing a private marker. `CredentialRepositoryImpl.saveUserConsent()` returned `Outcome.Error(DatabaseError("Credential storage operation failed"))` with a null cause. Exactly one insert attempt was observed.

The configured `Fido2Initializer` private file contained the fixed `CredentialRepository: Failed to save user consent` diagnostic. Assertions confirmed it omitted both the synthetic marker and SQL exception detail. This reaches the repository catch and configured private writer on the physical release-derived Android target.

## Limits

- The synthetic `UserConsentRecord` was allocated with `Unsafe` and reflection because public construction failed candidate RP validation. It is a branch harness, not evidence that ordinary UI input reaches this row.
- The SQL driver is a test proxy that throws at the SQLDelight boundary; no real SQLite backend failure, database-provider failure, Logcat route, rotation, fallback, process-death, or other device cohort was tested.
- The target was development-signed and used temporary R8 keep rules. Production signing/mappings and exact product APK reachability remain unverified.
- This adds one configured-private-writer observation for `CredentialRepositoryImpl`; it does not reconcile all 56 diagnostic source rows or complete T122.

## Retained artifacts

- `candidate-3b-t122-consent-save-diagnosticrelease-api29-20261124/TEST-Mi-A2-API29.xml`
- `candidate-3b-t122-consent-save-diagnosticrelease-api29-20261124/CredentialRepositoryConsentReleaseT122ProbeTest.kt`
- `candidate-3b-t122-consent-save-diagnosticrelease-api29-20261124/temporary-r8-keep-rules.txt`
- `candidate-3b-t122-consent-save-diagnosticrelease-api29-20261124/device-build-facts.txt`
- `candidate-3b-t122-consent-save-diagnosticrelease-api29-20261124/SHA256SUMS.txt`

