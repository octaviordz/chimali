# T168 Independent Security Review Disposition (`d44183459dc63d8c4cd18a3cccf344f592f0bcea`)

- **Overall Disposition:** `Pending` (T168 remains open; `promotion_eligible: false`, `publication: Pending`, `integration: Unverified`)
- **Reviewer Role & Independence:** Independent security reviewer evaluating the read-only sealed candidate packet at `t168-candidate-d441834-20261208/` without modifying the candidate packet or blank template.
- **Candidate Commit / Tree:** `d44183459dc63d8c4cd18a3cccf344f592f0bcea` (tree `0b677241f27a84057192422cd27ea73495840807`)
- **Candidate Run ID:** `d2175280-e3fd-4a37-af7d-72d67084169b` (308 suites, 1,955 tests, 1,950 passed, 5 skipped in `LeakCanaryMnemonicOwnerTest`, 68.395% repo instruction coverage)
- **Canonical Decision SHA-256:** `24c7ed97c8dcc642e57ec0c09aceb9038e28f7258bdf6321c9221166abf780da`
- **Target Baseline:** `f1fd56ba` / `7b9636c3` (`5826020c`); `:core:bluetooth` status `RemovedFromCandidate`

## Packet & Supplement Verification

- `verify-packet.py`: exited `0` (348 blank review rows, 731 source files, 637 usages, 3,672 integrity-indexed `candidate-run` files)
- `clipboard-runtime-api29-api35-20261208/verify-clipboard-runtime.py`: exited `0`
- `heap-api29-api35-20261208/verify-heap-runtime.py`: exited `0`

## Row Tally (348 Total Rows)

| Disposition | Count | Delta vs `237200aa` Effective Addendum (196 / 152) |
|---|---:|---:|
| `Accepted with limitations` | 195 | -1 (+7 upgraded, -8 downgraded) |
| `Unresolved` | 153 | +1 (-7 upgraded, +8 downgraded) |
| **Total** | **348** | **0** |

## Carry-Forward vs Reassessed Summary

1. **Directly Reassessed Delta Rows (7):**
   - `U-CORE-DOMAIN-ERROR-MODEL-001` (`DomainError.kt`): `Unresolved` -> `Accepted with limitations` (all 10 built-in subtypes override `toString()` to type-only; verified by `DomainErrorPrivacyTest` 1/1 in `d2175280`; direct `message`/`cause` reads remain caller-controlled).
   - `U-CORE-OUTCOME-ERROR-CAUSE-001` (`Outcome.kt`): `Unresolved` -> `Accepted with limitations` (`Outcome.Error(error).toString()` verified by `DomainErrorPrivacyTest` 1/1; `getOrThrow()`/`exceptionOrNull()` explicitly expose retained throwables).
   - `U-CORE-FUNCTIONAL-CATCHING-001` (`FunctionalCatching.kt`): remains `Accepted with limitations` with refreshed `FunctionalCatchingPrivacyTest` (4/4 passed in `d2175280`).
   - `U-APP-FOREGROUND-SESSION-001` (`MainActivity.kt`): remains `Accepted with limitations` with new `MainActivityForegroundOwnerLifecycleTest` (1/1 passed on API 35 AVD in `d2175280`).
   - `U-CLIP-OBSERVER-TEST-MANIFEST-001` (`app/src/androidTestClipboardAudit/AndroidManifest.xml`): `Unresolved` -> `Accepted with limitations` (moved manifest verified via `merged-observer-manifest.xml` and API 29/35 `clipboardAudit` observations in `clipboard-runtime-api29-api35-20261208/`, subject to `am kill` retention limit).
   - `U-PREF-PROTO-SEED-001` (`user_preferences.proto`): remains `Unresolved` (fields 9–10 schema drift resolved, but `.proto` remains unwired in Gradle, `matching_suite_count=0`, and `encryptedWalletSeed` erasure is unverified).
   - `U-CONSENT-USECASE-001` (`GetUserConsentUseCase.kt`): remains `Unresolved` (comment-only edit, `matching_suite_count=0`).

2. **Exact-`d441834` Clipboard & Heap Supplement Rows:**
   - Clipboard (`clipboard-runtime-api29-api35-20261208/`): `U-CLIP-OBS-HOST-CTRL-027`, `U-CLIP-OBSERVER-ISOLATION-TEST-001`, `U-CLIP-OBSERVER-TEST-MANIFEST-001`, `U-CLIP-TARGET-AUDIT-ACTIVITY-001`, `U-CLIP-TARGET-MANIFEST-001` upgraded to `Accepted with limitations` and `U-CLIP-OBSERVER-ACTIVITY-001` updated within `Accepted with limitations`, with the documented platform/process-kill limitation that `am kill` leaves the sensitive-flagged marker past the 30s deadline on API 29 and API 35.
   - Heap (`heap-api29-api35-20261208/`): `U-MNEMONIC-DEVTOOLS-001`, `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`, `U-CORE-PASSKEY-CREDENTIAL-MODEL-OWNER-001`, `U-FIDO-MANAGEMENT-SEARCH-OWNER-001`, `U-VAULT-LIST-STATE-OWNER-001`, `U-VAULT-ITEM-MUTABLE-OWNER-001`, and `U-APP-MNEMONIC-LEAK-TEST-001` remain `Accepted with limitations` with exact-`d441834` 40-HPROF evidence (0 strongly rooted post-disposal matches), noting unrooted matches remain with unknown origin and `VaultService`/`VaultRepositoryImpl` deletion orchestration is excluded (`OK (0 tests)`).

3. **Unsupported Historical `237200aa` Supplement Rows (8 Downgraded to `Unresolved`):**
   - `U-APP-CLIPBOARD-DI-001`, `U-APP-DIAGNOSTIC-VAULT-R8-001`, `U-APP-PROCESS-RESTART-TEST-001`, `U-APP-SHELL-OVERLAY-001`, `U-APP-SHELL-OVERLAY-TEST-001`, `U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001`, and `U-FIDO-LOCAL-PROFILE-DB-TEST-001` are downgraded from `Accepted with limitations` to `Unresolved` because `matching_suite_count=0` in `d2175280` and `prior-review/` supplements are historical `237200aa`/`d16d1526` artifacts (not `d441834` evidence).
   - `U-VAULT-REPOSITORY-READ-OWNER-001` is also downgraded to `Unresolved`: although template `matching_suite_count=0`, exact capture `d2175280` includes `VaultRepositoryImplIntegrationTest` (11/11 passed, report SHA-256 `3874c1e13a62c80015c4b71a4a7fc2ef54e1f5d94e2d4a841a822968d116e6cc`) covering returned-owner clearing and CRUD aggregate clearing on an in-memory SQLDelight JVM host driver; however, host-only evidence does not prove Android SQLite driver/WAL/media erasure or R8 behavior, and separately the `vaultRepositoryDelete...` `heapAudit` selector returned `OK (0 tests)` with no `d441834` heap evidence.

4. **Unchanged Carry-Forward Rows (320):**
   - All remaining 320 rows whose `candidate_source_sha256`, `matching_suite_count`, and `candidate-run` evidence are unchanged from `237200aa` carry forward their prior dispositions (`Accepted with limitations` or `Unresolved`), with historical `prior-review/` supplemental paths stripped.

## Accepted Limitations & Open Gates

- `am kill` retains synthetic sensitive-flagged clipboard marker past the 30s deadline on API 29 and API 35.
- 40-HPROF heap audit establishes 0 strongly rooted post-disposal matches, but unrooted matches remain with unknown origin and `VaultService`/`VaultRepositoryImpl` deletion orchestration is excluded (`OK (0 tests)`).
- `LeakCanaryMnemonicOwnerTest` has 5 skipped tests in standard `androidTest` (`shrunkDebug`).
- `run-as: unknown package: com.chimali.fido2.test` warning observed during capture.
- 153 rows remain `Unresolved`; `promotion_eligible` is `false`, `publication` is `Pending`, and `integration` is `Unverified`.
