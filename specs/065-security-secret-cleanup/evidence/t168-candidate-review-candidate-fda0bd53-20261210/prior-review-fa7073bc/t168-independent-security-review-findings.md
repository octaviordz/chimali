# T168 Independent Security Review Findings — Candidate `fa7073bc`

## 1. Six Focused Reassessments (`reassessment-completed.csv`)

1. **`U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001` (`AggregateService.kt`) — `Accepted with limitations`**
   - Both active aggregate implementations are invoked via `AggregateService`-typed references in exact capture `808f6e8c`: `VaultAggregateServiceImplTest` (`16/16`) and `PasskeyAggregateServiceImplTest` (`18/18`).
   - **Limits:** Synthetic/in-memory JVM host scope for exercised operations only; unexercised methods, other platforms, SQLite/WAL/media erasure, and R8 remain unverified.

2. **`U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001` (`EventStoreRepository.kt`) — `Accepted with limitations`**
   - Both active repository implementations are exercised via `EventStoreRepository`-typed references in `808f6e8c`: `EventStoreRepositoryImplTest` (`9/9`) and `PasskeyEventStorageOwnershipTest` (`24/24`).
   - **Limits:** Same synthetic/in-memory JVM host and storage/R8 limits.

3. **`U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001` (`SnapshotRepository.kt`) — `Accepted with limitations`**
   - Both active repository implementations are exercised via `SnapshotRepository`-typed references in `808f6e8c`: `SnapshotRepositoryImplTest` (`9/9`) and `PasskeyEventStorageOwnershipTest` (`24/24`).
   - **Limits:** Same synthetic/in-memory JVM host and storage/R8 limits.

4. **`U-SEC-MASTER-SEED-GENERATOR-API-001` (`MasterSeedGenerator.kt`) — `Accepted with limitations`**
   - Reusable abstract `MasterSeedGeneratorContractTest` runs via a `MasterSeedGenerator` interface reference against the sole Android production implementation (`Bip39MasterSeedGeneratorTest` `16/16` + `SecurityApiOwnershipContractTest` `3/3` in `808f6e8c`).
   - **Limits:** Covers only the documented 24-word profile, borrowed mnemonic, independent caller-owned outputs, and validation on JVM host for that single Android implementation; other platforms, device zeroization, and R8 remain unverified.

5. **`U-SEC-MASTER-SEED-PROVIDER-API-001` (`MasterSeedProvider.kt`) — `Accepted with limitations`**
   - Reusable abstract `MasterSeedProviderContractTest` runs via a `MasterSeedProvider` interface reference against the sole Android production implementation (`WalletMasterSeedProviderTest` `21/21` in `808f6e8c`).
   - **Limits:** Covers only owner/generation fencing, independent getter ownership, and import-buffer erasure on JVM host for that single Android implementation; other platforms, device heap, and R8 remain unverified.

6. **`U-APP-CLIPBOARD-DI-001` (`ChimaliApplication.kt`) — `Accepted with limitations`**
   - Exact-`fa7073bc` `VaultPasskeyWiringTest.productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder` (`1/1` in `supplemental-app-clipboard-di/TEST-VaultPasskeyWiringTest.xml`, API 35 ATD `shrunkDebug`) verifies Koin DI resolution of `ClipboardManagerService` from `ChimaliApplication` and isolated graphs in both module orders.
   - **Limits:** Proves DI binding resolution only; does not test clipboard publication, sensitivity flags, timed clearing, process termination (`am kill`), API 29, or production R8/signing.

## 2. Carry-Forward & Removal Continuity

- **342 Carry-Forward Main Rows:** Zero source SHA-256 changes vs `43aa3a9`; all 342 rows accepted for carry-forward (`236` `Accepted with limitations`, `106` `Unresolved`), preserving all `43aa3a9` limitations.
- **6 Removed Legacy Passkey Rows:** All 6 remain removed (`Accept carry-forward`, `Accepted with limitations`), with active passkey handling remaining in `feature/fido2`.
