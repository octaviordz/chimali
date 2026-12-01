# T168 Vault Delete Returned-State Cleanup Review — 2026-12-01

## Candidate identity and affected row

- Candidate commit: 0fef38a219f01d17fe438899b45caf523c5b033f
- Candidate tree: eef13cad10e47524ed318f00be5c1036ead71a09
- Affected usage: U-VAULT-REPOSITORY-READ-OWNER-001
- Candidate source: feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt
- Candidate source SHA-256: e5eb5ccfffbcd8e365815d5423ff94ca6bfa8fd94e778ed8bd8ff6608ff2780d

The existing reviewer response leaves this row unresolved because storage, runtime, and heap behavior are not fully evidenced. This addendum identifies an additional source-level cleanup gap in that candidate. It does not amend the canonical inventory or original response.

## Candidate source finding

AggregateService.execute transfers the resulting state to its caller, which owns its sensitive mutable arrays and must erase them at terminal use. VaultAggregateServiceImpl evolves the deleted event into a tombstone state and clears the previous state. VaultDecider copies title and payload into that returned deleted state.

In candidate 0fef38a, VaultRepositoryImpl.deleteItem checks whether execute succeeded and deletes the SQLDelight row, but discards the successful returned VaultState without calling clearSensitiveMemory. The deleted title and payload copies therefore remain in application heap until collection. The SQL deletion does not clear those returned arrays.

This is a candidate source finding, not a claim about provider, native, SQLDelight, or device heap retention. It should update the review rationale for the unresolved row; no prior reviewer disposition is changed here.

## Worktree remediation and validation

The modified worktree now retains the successful deleted state and clears it in a finally block around SQL deletion, including when SQL deletion throws. Repository integration tests capture the returned state and assert its title and payload arrays are zero after a normal delete and after a synthetic projection-delete exception. The exception case also verifies that deleteItem returns a sanitized error rather than exposing the thrown message.

- Worktree repository source SHA-256: 251fdf8d60bbd92ab60e78be46f4dbd5f318bb5c647e23c7b8bbe74e47968c1f
- Worktree regression-test source SHA-256: f2e9468d3cd01668f31781da8e66c9481c41f7fa8c3dd4a254b50039b084940b
- Validation command: `./gradlew.bat :feature:vault:testDebugUnitTest :feature:vault:ktlintCheck`
- Focused integration class result: 4 tests passed, 0 failures/errors/skips. The full Vault module suite passed 101 tests across 23 reports, with 0 failures/errors/skips; module KtLint passed.
- Latest integration test XML: `feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml`; SHA-256 `c98fc8948b294c741d01cf918d61d624fa37da77cd7340d85bdd6ed219f99213`

The exception-path tests now cover both `IllegalStateException` and Android `SQLException` from the projection deletion. They verify that the aggregate tombstone's title and payload arrays are zeroed and that each branch returns its exact sanitized `DomainError` value (`StorageError` or `DatabaseError`) with no original exception cause retained.

These checks ran on a modified worktree. The fix and regression test are not part of candidate 0fef38a and require a refreshed candidate before a candidate-specific reviewer disposition can accept them.

## Reviewer action

Please incorporate the candidate source finding into the reassessment of U-VAULT-REPOSITORY-READ-OWNER-001. For any refreshed candidate, verify the finally-based returned-state cleanup and the regression assertion against its exact source and test hashes. Keep database, provider/native, UI, and heap outcomes separate and unresolved unless candidate-bound evidence supports closure.
