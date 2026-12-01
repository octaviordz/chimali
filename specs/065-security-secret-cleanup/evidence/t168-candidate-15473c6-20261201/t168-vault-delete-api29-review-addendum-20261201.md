# T168 Vault Deletion API 29 Review Addendum

## Purpose

This addendum asks for a focused reassessment of `U-VAULT-REPOSITORY-READ-OWNER-001` using the physical API 29 heap capture recorded in `vault-delete-heap-worktree-api29-20261201/README.md`. It corrects the earlier statement that the Vault heap cohorts did not exercise `VaultRepositoryImpl.deleteItem` or the encrypted database projection. It does not replace or modify the original 347-row response or the 13-row follow-up response.

## Exact scope and source path

- Candidate context: commit `15473c612ff89c472805f945170854afad6d0bc3`; tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`.
- Execution: modified worktree at commit `cc47ffebca82b082fb5a71511a72de6e22ce0c52`; tree `f3c59769b4a0892d8715ebdda6964f403516b935`. The heap test source is a worktree change, so this capture is **not candidate-bound**.
- At capture commit `cc47ffeb`, the tracked production blob IDs for `VaultRepositoryImpl.kt` (`2c976eb554c2b938b8b7d214fa9eb9309648ea0b`), `VaultModule.kt` (`c4e81fb8cc018c5a3075e238fc4ee3969f821ee7`), and `EncryptedDriverFactory.kt` (`f495c5dbd2ddc9d457ff7c0780d7d9de136a7a6c`) matched candidate `15473c6`. The current worktree subsequently added a separate cancellation-propagation fix to `VaultRepositoryImpl.kt`; that later delta is recorded in `vault-cancellation-cleanup-worktree-20261201/README.md` and was not part of the heap capture. The newly added instrumentation method is `LeakCanaryMnemonicOwnerTest.vaultRepositoryDeleteClearsSyntheticReturnedStateOwners`.
- The test constructs a Koin graph using `databaseModule` and `vaultModule`. `vaultModule` binds `VaultService` to `VaultRepositoryImpl`; `databaseModule` uses `EncryptedDriverFactory` and SQLite3MultipleCiphers. It calls the resolved production `VaultService.saveItem` and `deleteItem`, verifies the synthetic row exists before deletion and is absent after deletion, and verifies the event aggregate is tombstoned. The returned tombstone state is cleared in a `finally` block.
- Physical device: Xiaomi Mi A2, Android 10 / API 29. Instrumentation result: `OK (1 test)`. This is a synthetic, debuggable `heapAudit` build. The variant uses isolated app ID `com.chimali.heapaudit`, so its app-private database is separate from the normal `com.chimali` package data; the audit app and test packages were uninstalled after capture.

## Observation summary

The capture has baseline, active, deleted, and terminal checkpoints. The positive-control object remained strongly rooted at all checkpoints. At the active checkpoint, title and CRDT marker arrays were rooted through the test's explicit static `VaultItem` owner; the payload marker was not rooted. At deleted and terminal checkpoints, no target markers were strongly rooted. Exact marker matches that were not rooted remain in the dumps with unknown origin and lifetime. Counts, raw HPROF hashes, inspector identity, APK hashes, and restricted-storage details are recorded in the linked README and `SHA256SUMS.txt`.

## Limits

This supports only a bounded claim about Java strong reachability for the exercised synthetic deletion path and captured checkpoints. It does not demonstrate SQLCipher/SQLite page or WAL erasure, driver/page-cache copies, all production owners, native/provider/media copies, zeroization, physical erasure, production signing/R8 behavior, or other devices. It is not candidate-bound because the instrumentation source and capture were produced in the modified worktree. The raw HPROFs remain outside Git in the access-restricted folder named in the README.

## Requested reviewer record

Please assess only this addendum and record:

1. Whether the source-path correction is accurate: the test resolves the production `VaultRepositoryImpl` and encrypted database modules described above.
2. Whether this evidence changes the disposition of `U-VAULT-REPOSITORY-READ-OWNER-001` for the narrow Java-heap reachability claim; choose `Accept with limitation`, `Unresolved`, or another explicit disposition.
3. Which limits above remain open, especially database/page/WAL, provider/native/media, release R8/signing, and candidate binding.
4. Whether this addendum changes any prior candidate-wide disposition. Unless explicitly justified, preserve the original `Do not approve` outcome and 343 unresolved rows; this worktree-only addendum cannot establish candidate-wide approval.

### Reviewer record

- Reviewer / role:
- Review date:
- Source-path correction: `Confirmed` / `Not confirmed` (explain):
- Row `U-VAULT-REPOSITORY-READ-OWNER-001` disposition:
- Rationale and accepted limitations:
- Candidate-wide disposition effect (if any):
