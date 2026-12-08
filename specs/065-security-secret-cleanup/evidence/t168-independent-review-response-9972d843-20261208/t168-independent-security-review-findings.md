# T168 Independent Security Review Findings (`9972d843a02d1f924519e8c8f5875feb67ea22d6`)

## 1. Removed Legacy Common-Domain Passkey Paths (6 Usages)

All six deleted paths (`Passkey.kt`, `PasskeyRepository.kt`, `Fido2Service.kt`, `PasskeyUseCases.kt`, `PasskeyId.kt`, `PasskeyTest.kt`) are verified absent from candidate `9972d843` (`current_source_present=False`) by `t168-passkey-removal-review-candidate-9972d843-20261208/verify-packet.py`. Capture `e61b16ac` builds and passes 307 suites / 1,947 tests with no remaining callers, DI bindings, or tests referencing these legacy contracts. All 6 removal rows (including the 3 present in the 348-row CSV: `U-CORE-PASSKEY-REPOSITORY-API-001`, `U-CORE-PASSKEY-SERVICE-API-001`, `U-CORE-PASSKEY-USECASE-API-001`) are dispositioned `Accepted with limitations`, noting that active passkey models and services remain in `feature/fido2`.

## 2. Candidate-Bound `9972d843` Supplements (8 Folders)

1. **`t168-vault-read-heap-9972d843-20261208/` (`U-VAULT-REPOSITORY-READ-OWNER-001`, `U-VAULT-ITEM-MUTABLE-OWNER-001`):**
   - Two `heapAudit` device runs (`1/1` each on physical Xiaomi Mi A2 API 29 and Android Test ATD API 35, 8 restricted HPROFs) verify `VaultViewModel.LoadItems` -> `VaultService.getItems` -> `VaultRepositoryImpl` -> `VaultService.deleteItem`: `3` strongly rooted active matches drop to `0` strongly rooted matches at deleted and terminal checkpoints (positive controls remain rooted).
   - Combined with `VaultRepositoryImplIntegrationTest` (`11/11` in `e61b16ac`), `U-VAULT-REPOSITORY-READ-OWNER-001` is upgraded to `Accepted with limitations` and `U-VAULT-ITEM-MUTABLE-OWNER-001` is updated within `Accepted with limitations`. **Limits:** `24` unrooted target matches of unknown origin remain; failure/cancellation device heap paths, SQLite/WAL/media erasure, production R8/signing, and real secrets remain unverified.
2. **`t168-process-restart-api29-9972d843-20261208/` (`U-APP-PROCESS-RESTART-TEST-001`):**
   - Two-phase `ProductionAppProcessRestartTest` executed on physical Mi A2 (API 29) in `shrunkDebug` (`1/1` registration, force-stop `.shrunk`, `1/1` fresh-process recovery/signing, disposable packages cleaned up). Upgraded to `Accepted with limitations` (preserving `shrunkDebug`, synthetic data, single device, no heap/WAL/R8 proof).
3. **`t168-vault-ui-api29-9972d843-20261208/` (5 Vault UI rows):**
   - 30/30 cases across 4 `debug` androidTest suites passed on physical Mi A2 (API 29) with synthetic in-memory data (`VaultOwnershipNavigationTest`, `VaultListScreenTest`, `LabelManagerLifecycleCleanupTest`, `VaultInputPolicyInstrumentationTest`). All 5 rows upgraded to `Accepted with limitations` for their narrow UI/lifecycle/input-policy scope.
4. **`t168-vault-entry-draft-ownership-9972d843-20261208/` (`U-VAULT-PASSWORD-ENTRY-UI-001`, `U-VAULT-CARD-ENTRY-UI-001`, `U-VAULT-NOTE-ENTRY-UI-001`):**
   - `MutableDraftFieldTest` (`4/4` `debugUnitTest` on zero-vault-diff descendant commit) plus `VaultOwnershipNavigationTest` on API 29 verify `PasswordDraft`/`CreditCardDraft`/`SecureNoteDraft` ownership, redaction, and Compose disposal `clear()` binding. Upgraded to `Accepted with limitations`; IME/provider/renderer/OS copies, screen-private erasure, heap release, and R8 remain limits.
5. **`t168-test-source-report-crosswalk-9972d843-20261208/` (7 rows):**
   - Exact `e61b16ac` reports for `AppShellWithOverlayTest` (2/2), `LocalProfileLifecycleTest` (7/7), `AuthenticationPromptScreenTest` (7/7), `PairedDevicesSectionLifecycleTest` (1/1), `LifecycleClearedStateTest` (1/1), and `EditPairedDeviceScreenLifecycleTest` (1/1). All 7 upgraded to `Accepted with limitations` (noting `d441834` physical API 29 local-profile run does not transfer to `9972d843`).
6. **`t168-source-report-crosswalk-followup-9972d843-20261208/` (10 rows):**
   - 9 rows (`U-APP-STARTUP-PERMISSION-LOG-001`, `U-CONSENT-USECASE-001` via `GetUserConsentUseCaseTest` 19/19 including failure/cancellation cleanup cases, `U-FIDO-LOG-WRITER-001`, `U-FIDO-PAIRED-ALIAS-REPOSITORY-CONTRACT-001`, `U-FIDO-PERF-DIRECT-LOG-OWNER-001`, `U-FIDO-PERF-DIRECT-LOG-PROFILER-001`, `U-FIDO-RP-REPOSITORY-INTERFACE-OWNER-CONTRACT-001`, `U-FIDO-WARMUP-LOG-001`, `U-SEC065-VAULT-009-CUSTOM-FIELD`) upgraded to `Accepted with limitations` for their narrow host/privacy/ownership scopes.
   - `U-FIDO-DB-SCHEMA-001` remains `Unresolved` because `Fido2DatabaseCredentialMigrationTest` (2/2) verifies migration mechanics only, not SQLite/WAL/media erasure.
7. **`t168-owner-report-crosswalk-followup-9972d843-20261208/` (11 rows):**
   - `U-VAULT-REPOSITORY-READ-OWNER-001` (with Group B heap evidence), `U-FIDO-BT-CONFIG-DEVICE-LOG-001` (1/1), and `U-VAULT-STATE-OWNER-001` (2/2) are `Accepted with limitations`.
   - `U-PREF-MODEL-001` (`UserPreferencesSerializerTest` 8/8 + `UserPreferencesDataStoreTest` 1/1) and 7 interface/API/model contract rows (`U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001`, `U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001`, `U-FIDO-PAIRED-HOST-MODEL-001`, `U-CRYPTO-AES-GCM-API-001`, `U-CRYPTO-HMAC-API-001`, `U-SEC-MASTER-SEED-GENERATOR-API-001`, `U-SEC-MASTER-SEED-PROVIDER-API-001`) remain `Unresolved` with updated `e61b16ac` attribution because concrete implementation/adjacent tests do not establish wallet-seed erasure or general interface contracts.
8. **`t168-performance-metadata-crosswalk-9972d843-20261208/` (2 rows):**
   - `U-FIDO-MEASUREMENT-REPORT-JSON-OUTPUT-001` (1/1) and `U-FIDO-SIMULATED-WORKLOAD-METADATA-001` (13/13) upgraded to `Accepted with limitations` for synthetic serializer/workload metadata only.

## 3. Prior Concern Continuity

- **Clipboard lifecycle & termination (`am kill`):** Limitation preserved from `d441834` (sensitive-flagged marker persists past 30s deadline on `am kill`).
- **Exceptional cleanup (`DomainError`, `Outcome`, `FunctionalCatching`, `GetUserConsentUseCase`):** `DomainError`/`Outcome`/`FunctionalCatching` carry forward from `d441834`; `GetUserConsentUseCase` upgraded via `GetUserConsentUseCaseTest` (19/19).
- **Bluetooth handling & removed `:core:bluetooth`:** Removed-module proof preserved; `BluetoothHidConfigProvider` upgraded via `BluetoothHidConfigProviderPrivacyTest` (1/1).
- **Remaining open gates:** 120 `Unresolved` rows, production signing/R8, real-secret/WAL/media erasure, `run-as` cleanup warning, and transformed-target-only comparison keep T168 open and overall disposition `Pending`.
