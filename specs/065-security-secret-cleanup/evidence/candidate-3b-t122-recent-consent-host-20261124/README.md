# Candidate 3b recent-consent missing-row host probe

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt`, candidate SHA-256 `789B70CB0E5A6573BDF6CF5FDB14D2AF9A76B0B7836502F6B3A4A102FE4A627C`.
- Probe: directly invoked `getRecentUserConsent()` with a mocked DAO throwing a synthetic `NoSuchElementException` marker.
- Result: 1/1 passed. The returned flow was empty; captured diagnostics contained exactly the fixed `CredentialRepository: Failed to get recent user consent` message; the marker was absent.
- Scope: host catch/output evidence only. Android Logcat, `Fido2Initializer` private-file routing, normal release reachability, R8 and production signing remain UnVerified.

## Retained files

- `probe-source.kt` — exact temporary test source.
- `TEST-CredentialRepositoryGetRecentUserConsentT122ProbeTest.xml` — JUnit result.
- `commands.md` — exact test invocation.
- `artifact-hashes.txt` — expected artifact and candidate source digests.
