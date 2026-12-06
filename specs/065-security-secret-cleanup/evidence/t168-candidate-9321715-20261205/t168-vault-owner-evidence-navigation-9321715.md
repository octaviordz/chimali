# Vault caller-owned owner evidence navigation — candidate 9321715

**Purpose:** Help the independent reviewer locate the exact-candidate evidence for `U-VAULT-ITEM-MUTABLE-OWNER-001` and reconcile the earlier proxy-service concern. This is an implementation-author navigation note, not a reviewer disposition or acceptance. The reviewer owns all response fields and may keep the row unresolved.

## Candidate identity

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Candidate capture: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`

## API contract and production binding

`feature/vault/src/main/java/com/chimali/feature/vault/api/VaultService.kt` defines `VaultItem.clearMemory()`, which zeroes the item's mutable title, payload, and CRDT arrays. The `VaultService` interface exposes `getItems`, `saveItem`, and `deleteItem`; it does **not** expose `VaultService.clearMemory()`. `getItems` transfers each returned `VaultItem` to the caller, so the caller that retains an item is responsible for releasing that owner.

`feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultModule.kt` binds `VaultService` to `VaultRepositoryImpl`. The candidate's `LeakCanaryMnemonicOwnerTest.vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` creates a test Koin graph containing the production `coreDataModule` and `vaultModule`, then resolves `koin.get<VaultService>()`. It does not use a proxy for `VaultService`. The graph substitutes a synthetic `MasterSeedProvider` and uses a disposable encrypted database; those are test fixtures, not production signing or storage evidence.

The exact-candidate API 35 `heapAudit` run `932-api35-vault-delete-retry1-20261205` passed one instrumentation test with zero collector cleanup errors. Its test saves a synthetic item, reads the returned owner through the production service, deletes the item through the production service, checks the encrypted database row is absent, and inspects the event-sourced deleted state. **The test explicitly calls `retainedItem.clearMemory()` itself after deletion.** It therefore verifies the returned model's cleanup operation and the production delete/read path; it does not show that `VaultService` automatically clears a caller-owned object or that a `VaultService.clearMemory()` method exists.

The sanitized manifest is `heap-api35-20261205/heap-evidence-manifest.json` (SHA-256 `7b99f0b58771b3408f5e5dee7fdee6ec5aa2b9cc0d1692df253f04a581d63ff3`). It records baseline, active, deleted, and terminal checkpoints. Positive-control objects remained strongly rooted in each dump; target markers were strongly rooted while active and had zero strongly rooted matches at deleted and terminal checkpoints. Unrooted matches remain, so this does not prove byte zeroization, physical erasure, or absence of all heap copies.

## Application caller cleanup

`feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultViewModel.kt` has two relevant owner paths:

- `onCleared()` clears the selected item and every item still in the ViewModel list.
- After successful `deleteItem`, the ViewModel clears the selected item, removes the deleted list item, calls `clearMemory()` on that removed owner, and then reloads. Removal and clearing happen before reload, so a reload error cannot restore the old item in state.

The exact-candidate host test `VaultViewModelTest.successful delete erases and removes listed item when reload fails` passes in the retained 20-case report. It uses a mocked `VaultService` and directly asserts removal/zeroing when reload fails; it is a ViewModel behavior test, not a database, service-binding, or heap test.

`VaultRepositoryImplIntegrationTest.clearingReturnedItemOwnersDoesNotMutatePersistedVaultData` also passes in the exact candidate's 11-case host report. It verifies the production repository returns mutable owners independent of the persisted encrypted projection, and clearing one returned owner does not corrupt a subsequent read. It does not establish cleanup of every caller's retained references.

## Candidate-bound source and report digests

| Artifact | SHA-256 |
| --- | --- |
| `app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt` | `370f79fe621baa207690b4e98166b01ebb49da7bd4bf8e22396b9197c1659c2c` |
| `feature/vault/src/main/java/com/chimali/feature/vault/api/VaultService.kt` | `54cd40e02fd9d16e2813d1580dbe463cd0c3d97c2d365fbf1aa496881a935136` |
| `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultModule.kt` | `d56e1697b48b11ecac3a4ae160c17198e1733daff78dc99a0bbd0ef6828bb644` |
| `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt` | `8043fb50609ea22f41a03c9a61c1cd7cfa4dd0acc7050aa12b1b48b737e313f8` |
| `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultViewModel.kt` | `334d888466bb3aa672ae3dd0c484e955457ba7de0086ba83ac7142024850a8ae` |
| `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultViewModelTest.kt` | `a594d646fbb9ece8f554501bd6ea9b2bfb79b94fd06371124daca719ecc440a4` |
| `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultRepositoryImplIntegrationTest.kt` | `ced2010a234c6ec0903ff57e7309422092ee1d1918668b7ee3697a95afaab8a6` |
| Candidate `VaultViewModelTest` XML report | `ba4ddb7525c5cd133dcdb61f0fc7f3da83db7c248542f76b9684c1826c82ec4` |
| Candidate `VaultRepositoryImplIntegrationTest` XML report | `d9a8d1342cff963c71d4abeb0b83be7062a74df5ed1b798b6bdf59a32deb68f2` |
| API 35 heap manifest | `7b99f0b58771b3408f5e5dee7fdee6ec5aa2b9cc0d1692df253f04a581d63ff3` |

Review the call chains and limits directly at the candidate commit. These artifacts support narrow assertions about production service binding, mutable owner cleanup, and the ViewModel's deleted-item path; they do not establish provider/native/WAL/physical-media erasure, release R8/signing, or coverage of every caller.
