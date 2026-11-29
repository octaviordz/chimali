# CredentialRepositoryImpl reset SQL catch — exact candidate 3b host probe

## Candidate and source identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`, SHA-256 `789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c`.
- A temporary test-only parameterized mode was added to the existing `CredentialRepositoryImplTest` host suite, run against unchanged candidate product sources, and removed from the candidate worktree after capture.

## Procedure and result

The `reset` mode supplied an empty synthetic credential flow, then configured the mocked `RelyingPartyDao.clearAuthenticatorMetadata()` to throw `android.database.SQLException` containing a synthetic marker and cause. `CredentialRepositoryImpl.resetAuthenticator()` returned the fixed `DatabaseError` result with null cause. `CapturedDiagnostics` asserted the exact fixed Kermit message `CredentialRepository: Failed to reset authenticator`; the shared assertions confirmed the marker was absent from the error and captured diagnostics.

Focused command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests' --no-configuration-cache --max-workers=1`. The inner suite passed 46/46 tests, including the added `[8] reset` case; zero failures, errors or skips. The retained sanitized XML and test source snapshot are in `candidate-3b-t122-credential-repository-reset-catch-host-20261126/`.

## Limits

This moves one error branch to **Host-only, limited**. It verifies the repository catch and fixed Kermit output using a mock DAO and host capture. It does not exercise a real SQLite/SQLDelight failure, configured Android Logcat/private-file destinations, release/R8 behavior, production signing, or ordinary production routing of reset. It does not establish the complete reset workflow or storage erasure. T122 remains open.
