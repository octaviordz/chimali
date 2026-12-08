# T168 Independent Security Review Findings (`d44183459dc63d8c4cd18a3cccf344f592f0bcea`)

## 1. Seven Delta Usage IDs

1. **`U-CORE-DOMAIN-ERROR-MODEL-001` (`DomainError.kt`, `b8653756...`) — `Accepted with limitations`**
   - All 10 built-in `DomainError` subtypes now override `toString()` to return `"DomainError.<Subtype>"`, omitting `message` and `cause`.
   - `DomainErrorPrivacyTest` (`1/1` passed in `d2175280`) asserts both `error.toString()` and `Outcome.Error(error).toString()` omit synthetic secret markers and cause messages across all 10 subtypes.
   - **Limitation:** Reading `message` or `cause` directly, or defining custom `DomainError` subtypes outside the sealed built-ins, remains caller-controlled.

2. **`U-CORE-OUTCOME-ERROR-CAUSE-001` (`Outcome.kt`, `2273660a...`) — `Accepted with limitations`**
   - `Outcome.Error` stringification with built-in `DomainError` is covered by `DomainErrorPrivacyTest` (`1/1`), and KDoc clarifies that `getOrThrow()` and `exceptionOrNull()` explicitly expose retained throwables.
   - **Limitation:** Callers invoking `getOrThrow()` or `exceptionOrNull()` can still surface throwable messages/stacks to downstream handlers or logs.

3. **`U-CORE-FUNCTIONAL-CATCHING-001` (`FunctionalCatching.kt`) — `Accepted with limitations`**
   - `FunctionalCatchingPrivacyTest` (`4/4` passed in `d2175280`) updated to assert `"DomainError.UnknownError"`.
   - **Limitation:** Caller-supplied `errorMessage` and custom `onError` mappings remain unsanitized.

4. **`U-APP-FOREGROUND-SESSION-001` (`MainActivity.kt`) — `Accepted with limitations`**
   - New `MainActivityForegroundOwnerLifecycleTest.stoppingMainActivityCancelsForegroundOwnerAndPreservesAuthenticatorOwner` passed `1/1` on API 35 AVD (`shrunkDebug`, `d2175280`), proving `onStop` cancels `MasterSeedOwnerKind.FOREGROUND` while preserving `MasterSeedOwnerKind.AUTHENTICATOR`.
   - **Limitation:** API 29 physical-device execution, non-`onStop` lifecycle paths, and post-cancellation memory zeroization are not proven by this test alone.

5. **`U-CLIP-OBSERVER-TEST-MANIFEST-001` (`app/src/androidTestClipboardAudit/AndroidManifest.xml`, `d1b2b16b...`) — `Accepted with limitations`**
   - Relocated from `clipboardAuditAndroidTest` to `androidTestClipboardAudit`; `clipboard-runtime-api29-api35-20261208/merged-observer-manifest.xml` (`c013392b...`) confirms the merged manifest and observer instrumentation execute on API 29 and API 35.

6. **`U-PREF-PROTO-SEED-001` (`user_preferences.proto`, `aaae0143...`) — `Unresolved`**
   - Fields 9–10 (`bluetooth_transport`, `bluetooth_transport_selected_at_epoch_millis`) align with Kotlin `UserPreferences`, resolving schema drift. However, `.proto` remains unwired in Gradle (`matching_suite_count=0`) and `encryptedWalletSeed` String/storage erasure is unverified.

7. **`U-CONSENT-USECASE-001` (`GetUserConsentUseCase.kt`, `1686f06a...`) — `Unresolved`**
   - Comment-only change (`// Optional request context has no defined product purpose or retention policy.`) with `matching_suite_count=0` and no runtime/heap supplement.

## 2. Exact-`d441834` Runtime Supplements

- **Clipboard (`clipboard-runtime-api29-api35-20261208/`):**
  - 4 `clipboardAudit` observations on Mi A2 (API 29) and Android ATD (API 35), `verify-clipboard-runtime.py` exited `0`.
  - Scheduled cleanup (`ClearRequestSubmitted` -> absent) and observer isolation succeeded, but `am kill` retains the synthetic sensitive-flagged clipboard marker past the 30s deadline on both API 29 and API 35.
- **Heap (`heap-api29-api35-20261208/`):**
  - 5 `heapAudit` cohorts (10 `1/1` runs across API 29 and API 35, 40 restricted HPROFs), `verify-heap-runtime.py` exited `0`.
  - Positive controls were rooted in all 40 HPROFs; 0 strongly rooted target matches remained post-disposal/deletion/terminal.
  - **Limitations:** Unrooted target matches remain with unknown origin, and `vaultRepositoryDelete...` selector was excluded (`OK (0 tests)`), leaving `VaultService`/`VaultRepositoryImpl` deletion orchestration untested (`U-VAULT-REPOSITORY-READ-OWNER-001` downgraded to `Unresolved`; `U-VAULT-ITEM-MUTABLE-OWNER-001` and `U-APP-MNEMONIC-LEAK-TEST-001` narrowly scoped to `VaultViewModel` deletion).

## 3. Comparison Artifacts, `:core:bluetooth` Removal, and Historical `prior-review/`

- `comparison/` and `comparison-diagnostic-incomplete-baseline/` are comparison-only and do not establish candidate `d441834` acceptance.
- `:core:bluetooth` removal (`RemovedFromCandidate`) is verified by `verify-packet.py`.
- Because `README.md` designates `prior-review/` pre-candidate/dirty-worktree `runtime-supplements/` from `237200aa`/`d16d1526` as comparison-only and not `d441834` evidence, the 8 rows whose `237200aa` acceptance depended on those historical supplements (`U-APP-CLIPBOARD-DI-001`, `U-APP-DIAGNOSTIC-VAULT-R8-001`, `U-APP-PROCESS-RESTART-TEST-001`, `U-APP-SHELL-OVERLAY-001`, `U-APP-SHELL-OVERLAY-TEST-001`, `U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001`, `U-FIDO-LOCAL-PROFILE-DB-TEST-001`, and `U-VAULT-REPOSITORY-READ-OWNER-001`) are marked `Unresolved` for `d441834`.
- **Correction for `U-VAULT-REPOSITORY-READ-OWNER-001`:** Although template `matching_suite_count=0`, exact capture `d2175280` does contain `VaultRepositoryImplIntegrationTest` (`11/11` passed; `candidate-run/reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml`, SHA-256 `3874c1e13a62c80015c4b71a4a7fc2ef54e1f5d94e2d4a841a822968d116e6cc`), including `clearingReturnedItemOwnersDoesNotMutatePersistedVaultData` and `createUpdateReadAndDeleteProjectsAllVaultTypes`. Because that suite is JVM host-only (in-memory SQLDelight driver, synthetic data) and does not prove Android driver/WAL/media erasure or R8 behavior—and separately the `vaultRepositoryDelete...` `heapAudit` selector returned `OK (0 tests)` with no `d441834` heap evidence—the row remains `Unresolved`.
