# Focused Review Clarification — `U-VAULT-ITEM-MUTABLE-OWNER-001`

## Exact candidate

- Candidate commit / tree: `2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce` / `e31e5db2b5642527429d2e9aa5380389d98a961f`
- Capture run: `d7160b74-d02b-4149-8a40-a119394ddae7`
- Test source: `app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt`
- Candidate test-source SHA-256: `370f79fe621baa207690b4e98166b01ebb49da7bd4bf8e22396b9197c1659c2c`
- Reviewer row: `U-VAULT-ITEM-MUTABLE-OWNER-001`, completed response CSV row 315.

## Requested clarification

The current rationale says there is no production `VaultService.clearMemory` or production read-ownership runtime proof because `vaultdetail` and `vaultpayload` use a proxy service. Please reassess that statement against the separate exact-candidate `vaultdelete` cohort before finalizing row 315. The reviewer may keep the row `Unresolved`, but should acknowledge the applicable production-path evidence and state what required part of the row remains uncovered.

## Candidate-bound evidence to consider

1. The candidate test method `LeakCanaryMnemonicOwnerTest#vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` builds a test Koin graph with the production `vaultModule` and `coreDataModule`; candidate `VaultModule.kt` blob `c4e81fb8cc018c5a3075e238fc4ee3969f821ee7` (SHA-256 `d56e1697b48b11ecac3a4ae160c17198e1733daff78dc99a0bbd0ef6828bb644`) binds `VaultService` to `VaultRepositoryImpl`.
2. The test resolves `koin.get<VaultService>()`, saves one synthetic `VaultItem`, reads it back through `vaultService.getItems(null)`, tracks its mutable title/payload/CRDT buffers, deletes the item, and calls `retainedItem.clearMemory()` before dropping the caller reference and taking the `deleted` heap checkpoint.
3. Candidate `VaultItem.clearMemory()` is defined in `feature/vault/src/main/java/com/chimali/feature/vault/api/VaultService.kt`; it fills the title, payload, and CRDT arrays with zero values. `VaultService` itself has no `clearMemory()` method, so the review wording should name `VaultItem.clearMemory()` when referring to the mutable item owner.
4. The exact-candidate heap row map already maps `c2f-api29-vault-delete-20261205` and `c2f-api35-vault-delete-20261205` to `U-VAULT-REPOSITORY-READ-OWNER-001`; the reviewer accepted that row with limitations based on this single synthetic delete scenario. The same read-and-clear flow is relevant to the caller-owned `VaultItem` row, although its broader query/transfer/failure/cancellation contract may remain unproven.

## Requested reviewer action

Please record one of these candidate-specific outcomes for `U-VAULT-ITEM-MUTABLE-OWNER-001`:

- Narrow acceptance with limitations for the production `VaultRepositoryImpl.getItems` → returned `VaultItem.clearMemory()` behavior shown by the `vaultdelete` cohort; or
- Retain `Unresolved`, explicitly acknowledging that cohort and explaining which required ownership/lifecycle behavior it does not establish (for example multi-item/partial mapping, dispatcher cancellation, production R8/signing, or unrooted/native/provider/storage erasure).

If the row disposition or rationale changes, return a reviewer-authored response revision/addendum and refresh the reviewer package SHA-256 manifest. Do not edit the implementation author's candidate packet, blank template, or this clarification request as if they were reviewer-authored.
