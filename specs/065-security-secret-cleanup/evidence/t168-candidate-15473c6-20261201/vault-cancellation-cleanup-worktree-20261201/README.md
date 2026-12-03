# T168 Vault Cancellation Cleanup Regression — Worktree Evidence

## Scope

This validates cancellation cleanup in `VaultRepositoryImpl.saveItem` and `deleteItem` on the modified worktree. It is not candidate-bound evidence and does not alter the existing reviewer disposition.

## Finding and change

Before the production change, a focused delete cancellation test failed: `CancellationException` was caught by the broader `IllegalStateException` handler and converted into `Outcome.Error(StorageError)`. Added explicit cancellation rethrows ahead of the storage catches in both `saveItem` and `deleteItem`.

The regression tests verify:

- cancellation from the delete projection propagates as cancellation, while the returned `VaultState` title and payload are cleared by the existing `finally` block;
- cancellation from aggregate save propagates as cancellation, while the `VaultCommand` sensitive buffers are cleared by its existing `finally` block.

## Identity and validation

- Repository HEAD: `cc47ffebca82b082fb5a71511a72de6e22ce0c52`; tree `f3c59769b4a0892d8715ebdda6964f403516b935`.
- Production source SHA-256: `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt` — `f3d9f0b8289a5398e45b5fac37ded028e77008d53f6fe60fcd44007c76350572`.
- Test source SHA-256: `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultRepositoryImplIntegrationTest.kt` — `f11bbafd3b0bb71c66a4cc62c30fbc0e3d247f16b13add70d2d46f853e2ca18d`.
- Command: `.\gradlew.bat :feature:vault:testDebugUnitTest --tests com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest --no-configuration-cache --console=plain`.
- Result: 6 tests, 0 failures, 0 errors, 0 skipped.
- XML report SHA-256: `c8010f37b7da64512615693f78775062013933e91d123b136e4e6588cf86d640`.
- Command: `.\gradlew.bat :feature:vault:ktlintCheck --no-configuration-cache --console=plain` — passed.

This is local JVM unit-test evidence. It does not verify Android database runtime behavior, provider/native copies, SQLCipher page/WAL erasure, release R8/signing, or candidate-bound behavior. T168 remains open.
