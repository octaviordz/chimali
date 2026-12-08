# T168 reviewer correction request — vault repository read row (d441834)

## Purpose

Request a focused reassessment of `U-VAULT-REPOSITORY-READ-OWNER-001` in the independent review response for candidate `d441834`. This note does not change the reviewer’s disposition or claim runtime/heap erasure.

## Candidate-bound evidence found

The response rationale says this row is Unresolved because `matching_suite_count=0` in capture `d2175280`. However, the exact capture manifest records the required `feature/vault` unit suite:

- Candidate: `d44183459dc63d8c4cd18a3cccf344f592f0bcea`, tree `0b677241f27a84057192422cd27ea73495840807`.
- Capture: `d2175280-e3fd-4a37-af7d-72d67084169b`.
- Manifest suite: `com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest`, 11 tests executed, 11 successful, 0 failures/errors/skips.
- Report: `t168-candidate-d441834-20261208/candidate-run/reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml`; SHA-256 `3874c1e13a62c80015c4b71a4a7fc2ef54e1f5d94e2d4a841a822968d116e6cc`.
- Test source is present at the exact candidate Git blob `6551136f3f208de9bd3ca01382298218cf0e1715` (`feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultRepositoryImplIntegrationTest.kt`).
- Production source `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt` has SHA-256 `8043fb50609ea22f41a03c9a61c1cd7cfa4dd0acc7050aa12b1b48b737e313f8`, matching the candidate template row.

Relevant passing test cases include `clearingReturnedItemOwnersDoesNotMutatePersistedVaultData` (reads a synthetic item, clears each returned owner, then verifies a fresh read still matches persisted data) and `createUpdateReadAndDeleteProjectsAllVaultTypes` (exercises repository create/read/update/delete and checks mutable aggregate state is cleared after deletion). The XML and manifest are candidate-run artifacts, not the separate heap selector attempt.

## Limits and requested correction

This is JVM host evidence using an in-memory SQLDelight driver and synthetic data. It does not prove Android driver/native buffer behavior, database/WAL/media erasure, runtime heap release, production signing/R8, or real-secret behavior. The excluded `vaultRepositoryDelete...` heap selector returned `OK (0 tests)` and produced no heap evidence; keep that limitation separate.

Please reassess `U-VAULT-REPOSITORY-READ-OWNER-001` against the exact 11/11 host suite and its assertions. The row may remain Unresolved if the test scope is inadequate, but its rationale should not say there was no candidate-bound suite. Record the limited host-test coverage separately from the failed/empty heap-selector attempt and update the response checksum manifest if the row record changes. Keep the overall disposition Pending and T168 open.
