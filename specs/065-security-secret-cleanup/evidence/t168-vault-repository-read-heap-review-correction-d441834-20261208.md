# T168 reviewer correction request — repository read path in heap cohort (d441834)

## Purpose

Request reassessment of `U-VAULT-REPOSITORY-READ-OWNER-001` against the exact-candidate heap cohort. The reviewer’s corrected CSV acknowledges the JVM host suite but still says no d441834 heap supplement covers this row and cites only the excluded empty deletion selector.

## Exact-candidate read path

The retained cohort `vaultViewModelDeleteClearsSyntheticListedItemOwners` performs a real repository read before deletion:

- `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultModule.kt` binds production `VaultService` to `VaultRepositoryImpl` (candidate blob `c4e81fb8cc018c5a3075e238fc4ee3969f821ee7`).
- `VaultViewModel.LoadItems` calls `vaultService.getItems`; `VaultViewModel.kt` candidate blob is `91c70d59e3748088e49f7bf5eb7b0689c1843f60`.
- `LeakCanaryMnemonicOwnerTest.vaultViewModelDeleteClearsSyntheticListedItemOwners` obtains `VaultService` from `vaultModule`, saves a synthetic item, loads it through `VaultViewModel`, waits until the item is in list state, and captures the `active` heap checkpoint while the returned model is owned. It then deletes through that same service and captures `deleted` and `terminal` checkpoints.

The candidate-bound `heap-evidence-manifest.json` records one passing test on API 29 Mi A2 and one on API 35 ATD. Each run has `baseline`, `active`, `deleted`, and `terminal` checkpoints; the active checkpoint has 25 target marker matches / 3 strongly rooted, while deleted and terminal have 24 matches / 0 strongly rooted. The positive control remains present. The manifest and heap verifier are part of the packet at `t168-candidate-d441834-20261208/heap-api29-api35-20261208/`.

The distinct selector `LeakCanaryMnemonicOwnerTest#vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` did return `OK (0 tests)` and remains excluded. It is not the retained `vaultViewModelDelete...` test and does not erase the read-path evidence above.

## Limits and requested correction

This is synthetic `heapAudit` evidence for a successful in-app read/list owner followed by deletion in the heapAudit variant. It proves only the observed strong-root reachability at sampled checkpoints. Unrooted matches remain of unknown origin; this does not prove byte-level zeroization, SQLDelight/native/provider copies, WAL or physical-media erasure, failure/cancellation behavior, or production R8/signing.

Please update `U-VAULT-REPOSITORY-READ-OWNER-001` to acknowledge this exact-candidate read/list cohort, then decide whether the narrow observed owner lifecycle merits `Accepted with limitations` or remains Unresolved for the limits above. Do not conflate it with the failed selector. Keep the overall disposition Pending and T168 open.
