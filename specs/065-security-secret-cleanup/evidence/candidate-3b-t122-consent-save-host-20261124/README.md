# Candidate 3b consent-save SQL failure host probe

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`, candidate SHA-256 `789B70CB0E5A6573BDF6CF5FDB14D2AF9A76B0B7836502F6B3A4A102FE4A627C`.
- Test: one host test directly invokes the frozen `CredentialRepositoryImpl.saveUserConsent()` catch branch with a mocked DAO throwing `android.database.SQLException` containing a synthetic marker.
- Result: 1/1 passed. The Kermit test writer observed exactly the fixed `CredentialRepository: Failed to save user consent` message. The returned error was fixed `DatabaseError("Credential storage operation failed")` with null cause. The marker was absent from both the logger capture and returned error.
- This establishes the host catch/output branch only. It does not verify Android Logcat, `Fido2Initializer` private-file routing, production APK reachability, or release R8/signing. Configured destination evidence for this branch remains UnVerified.

## Retained files

- `probe-source.kt` — exact temporary test source.
- `TEST-CredentialRepositorySaveUserConsentT122ProbeTest.xml` — JUnit result.
- `commands.md` — exact invocation.
- `artifact-hashes.txt` — expected hashes for these artifacts and the frozen production source.
