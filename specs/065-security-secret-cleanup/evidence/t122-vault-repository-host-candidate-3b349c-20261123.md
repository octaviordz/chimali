# T122 Vault repository diagnostic host probe — 2026-11-23

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source: `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt`, SHA-256 `e5eb5ccfffbcd8e365815d5423ff94ca6bfa8fd94e778ed8bd8ff6608ff2780d`.
- Probe source: `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultRepositoryDiagnosticsPrivacyTest.kt`.
- Command: `:feature:vault:testDebugUnitTest --tests 'com.chimali.feature.vault.internal.VaultRepositoryDiagnosticsPrivacyTest'`.
- Environment: clean frozen-candidate worktree on Windows; Gradle 9.6.0; JDK 25; JVM host test. No Android device or installed package was used.
- Result: 1 test passed, 0 failures/errors/skips. The synthetic aggregate exception path is exercised with a synthetic item ID and exception marker. The captured Kermit messages exclude both values; the returned error excludes the exception text and has no cause.
- Retained report: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.feature.vault.internal.VaultRepositoryDiagnosticsPrivacyTest.xml`, SHA-256 `3FD6774C18F8F6E156B7030E31775FA2F34FCCA4A53CD52DB61D16C69243B973`.
- Disposition: Host-only, limited. This verifies one sanitized aggregate-failure path in the candidate source and in-memory Kermit writer. It does not exercise the production Android writer/destination, the read/SQL exception branches, device behavior, or other repository emitters. Those remain Unverified. T122 remains open.
