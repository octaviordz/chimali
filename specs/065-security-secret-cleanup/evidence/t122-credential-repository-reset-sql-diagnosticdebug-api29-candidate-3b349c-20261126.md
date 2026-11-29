# CredentialRepositoryImpl reset SQL failure — diagnosticDebug, physical API 29, candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source `CredentialRepositoryImpl.kt` is unchanged from candidate 3b (SHA-256 `789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c`).
- Test target: isolated, debuggable `diagnosticDebug` package `com.chimali.diagnosticdebug`; physical Xiaomi Mi A2, Android 10/API 29. No normal app package was replaced.
- The temporary instrumentation test source was removed from the frozen-candidate worktree after the run. Product sources were unchanged; the candidate checkout is clean.
- The full bounded test source, sanitized JUnit result, sanitized Logcat excerpt and build/device facts are in `candidate-3b-t122-credential-repository-reset-sql-api29-20261126/`.

## Procedure and result

The test opened an in-memory Android SQLite database with the candidate FIDO schema, inserted one synthetic relying-party row, and installed a temporary `BEFORE DELETE` trigger that raises a synthetic marker during `clearAuthenticatorMetadata()`. The credential table was empty, so `resetAuthenticator()` reached metadata cleanup without deleting or mutating credentials. The injected SQLite failure reached the repository's `SQLException` catch.

The repository returned the fixed `DatabaseError("Credential storage operation failed")` with a null cause. The `Fido2Initializer`-configured private writer contained the fixed `CredentialRepository: Failed to reset authenticator` label and omitted the trigger marker. PID-scoped process Logcat also omitted the marker. The isolated app/test packages were absent after the run; the normal `com.chimali` package remained installed.

Command: `:app:connectedDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.CredentialRepositoryResetDiagnosticDebugT122ProbeTest --no-configuration-cache --max-workers=1`. Build succeeded in 46 seconds; the focused test passed 1/1 with zero failures, errors or skips.

## Limits

This adds one **configured debug/test destination** observation for a synthetic SQL failure at the repository reset metadata-deletion branch. The database was an in-memory SQLite instance with a test-only trigger; no physical user database or production reset flow was exercised. It does not establish release/R8 routing, production signing, live HID, complete reset behavior, or all other repository branches. Independent semantic review remains pending; T122 remains open.
