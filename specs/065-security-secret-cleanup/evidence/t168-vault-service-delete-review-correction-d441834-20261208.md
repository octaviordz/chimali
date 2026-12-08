# T168 reviewer correction request — production vault delete path in heap cohort (d441834)

## Purpose

Request a focused correction to the d441834 review’s statement that the heap evidence does not exercise `VaultService` / `VaultRepositoryImpl` deletion orchestration. This note does not change a reviewer disposition or claim physical erasure.

## Exact-candidate success-path evidence

The retained heap cohort is `vaultViewModelDeleteClearsSyntheticListedItemOwners` (not the separate erroneous `vaultRepositoryDelete...` selector). It exercises the production service binding and deletion path:

1. `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultModule.kt` binds `VaultService` to `VaultRepositoryImpl`.
2. `LeakCanaryMnemonicOwnerTest.vaultViewModelDeleteClearsSyntheticListedItemOwners` obtains `VaultService` from `vaultModule`, creates/saves a synthetic item through it, loads the item, captures the active checkpoint, and calls `VaultIntent.DeleteItem`.
3. `VaultViewModel.deleteItem` invokes `vaultService.deleteItem(intent.id)`.
4. The test observes success, asserts the SQLDelight projection row is absent, asserts the aggregate is deleted, verifies title/payload/CRDT buffers are zeroed, drops references, and captures the deleted and terminal checkpoints.

Exact d441834 heap manifest `t168-candidate-d441834-20261208/heap-api29-api35-20261208/heap-evidence-manifest.json` binds this method to one passing run each on physical Mi A2/API 29 and API 35 ATD. The cohort produced baseline/active/deleted/terminal HPROFs per run, with positive controls retained and zero strongly rooted target matches after deletion. The heap verifier passes.

The separate selector `LeakCanaryMnemonicOwnerTest#vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` did return `OK (0 tests)` and produced no evidence. It must remain excluded; it does not negate the independently named successful `vaultViewModelDelete...` cohort.

## Limits and requested correction

This establishes only the successful synthetic deletion path through the real production `VaultService`/`VaultRepositoryImpl` binding in the heap-audit variant and strong-root observations at the captured checkpoints. It does not cover direct repository failure/cancellation branches, prove zero matches (unrooted matches remain of unknown origin), prove Android SQLite/WAL/native/physical-media erasure, or establish production signing/R8 behavior. It does not replace the distinct repository-read ownership question in `U-VAULT-REPOSITORY-READ-OWNER-001`.

Please correct the `U-VAULT-ITEM-MUTABLE-OWNER-001` evidence rationale / findings to acknowledge the included success-path repository deletion orchestration while keeping these limits open. Keep the failed selector separately recorded as excluded. Recompute reviewer response checksums after any update; overall T168 remains Pending/open.
