# T121 Vault list state owner — candidate 3b host reassessment

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Usage: `U-VAULT-LIST-STATE-OWNER-001`; classification `CLS-VAULT-001` / `CLS-VAULT-003`; boundary `BND-UI-005`.
- Production source SHA-256 from candidate inventory: `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultViewModel.kt` — `e5526a34c8299d3ba7238116781013f98b596a24c3105f0bdf51adffe41286df`.
- Test source SHA-256 from candidate inventory: `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultViewModelTest.kt` — `3cc2dc789a0b7d6423572e05b316b4646c5c197cd01e9f8fe39749aa43ed3bab`.
- Both source paths match the frozen candidate byte-for-byte.
- Candidate result: `candidate-3b-common-vault-results-20261122/vault/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml`, 19 tests, 0 failures/errors/skips; SHA-256 `1605A88BDBAB1ADA80BDD0D9442C476F6F1444CD19921BB8ACC8A5DDF6F6B6A5`.

## Outcome assertions

The candidate test source includes `clearing list items for background erases buffers and removes state references` and `list response completing after background cleanup is erased instead of restored`. Those assertions cover application-owned title/payload/CRDT arrays on the clear path and a deferred result that arrives after clear. The suite also covers clearing the ViewModel and stale selected-record completion. It provides candidate-bound host evidence for those named terminals; it is not a claim that all screen exit, reload, failure, or lifecycle outcomes are covered.

## Residual gaps

This is a JVM host suite. Android `ON_STOP` delivery, Compose renderer/accessibility/IME snapshots, provider copies, heap release, and physical/OEM behavior remain UnVerified. The previous `vault-list-background-owner.md` contains exploratory and earlier device observations; those were not used as candidate 3b runtime evidence. T121 remains open.
