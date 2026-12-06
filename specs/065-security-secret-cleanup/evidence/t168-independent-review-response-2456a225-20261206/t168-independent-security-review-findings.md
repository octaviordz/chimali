# Independent Security Review Findings — Candidate 2456a225

- **Candidate:** `2456a2254ef597ccd63e5e34af9626a04c869720` (tree `a546944d4dbb5a92c428271ab05e4ab98bbc108f`)
- **Capture Run:** `24f1564c-3386-4f33-9bc8-99ab3c2b8b2c`
- **Review Date:** `2026-12-06`
- **Reviewer:** Antigravity (Independent Security Reviewer)

## Findings on Newly Mapped & Reassessed Areas

1. **SQLDelight Queries (`U-CONSENT-SQL-001`, `U-RP-SCHEMA-001`, `U-FIDO-RP-STATISTICS-QUERY-REMOVAL-001`, `U-PASSKEY-SCHEMA-001`)**
   - `SensitiveSqlDelightQueriesTest` (`3/3` passed in `24f1564c`) exercises generated consent, relying-party, and passkey queries against in-memory SQLite, checks BLOB-backed projections, and confirms the removed `get_top_relying_parties` query is absent.
   - `Accepted with limitations` for generated query/API correctness in in-memory SQLite; does not establish generated mapper copies, Android/iOS SQLite driver/native buffers, WAL/page copies, or physical storage erasure.

2. **Interface-Typed Credential Repository (`U-FIDO-CREDENTIAL-REPOSITORY-API-OWNER-001`)**
   - `CredentialRepositoryImplTest` (`15/15` passed in `24f1564c`) holds the implementation through the public `CredentialRepository` interface for its exercised contract methods (retaining concrete reference only for the test hook). `Accepted with limitations` for those exercised contract paths; unexercised callers and storage/native erasure remain out of scope.

3. **Clipboard DI Wiring (`U-APP-CLIPBOARD-DI-001`)**
   - `t168-clipboard-di-wiring-review-2456a225-20261206/` attributes `VaultPasskeyWiringTest#productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder` (1 case in 5-case suite), proving production Koin graph resolution (`ClipboardManagerService` -> `AndroidClipboardManagerService`) and module-order compatibility. `Accepted with limitations` for DI resolution only; clipboard data lifecycle and production R8/signing remain unverified.

4. **Two-Phase Process Restart (`U-APP-PROCESS-RESTART-TEST-001`)**
   - `t168-process-restart-followup-2456a225-20261206/` (API 35 ATD) and `t168-process-restart-api29-followup-2456a225-20261206/` (physical Mi A2 API 29) both pass `2/2` phases with verified post-run package absence. `Accepted with limitations` for synthetic credential persistence and assertion signing across process recreation in `shrunkDebug`; R8 optimizations are disabled in `shrunkDebug`, and production signing, live HID, OEM breadth, and storage/heap erasure remain unverified.

5. **Clipboard Lifecycle Supplement (`clipboard-api29-api35-20261206/`, 16 Observations)**
   - Scheduled cleanup, repeated-copy, manual clear, and safe ownership skips passed on both API 29 Mi A2 and API 35 ATD. However: API 29 locked-sleep attempt 1 is `Unverified` (keyguard blocked; attempt 2 safe-skip passed after owner unlock); API 35 replacement attempt 1 is `Unverified` (retry2 passed); **ordinary `am kill` retains the synthetic marker past 30s on both devices**; **`am force-stop` remains `Unverified`**; and the owner-authorized post-test clear receipt is a separate intervention, not automatic-clear evidence.

6. **Heap Supplement (`heap-api29-api35-20261206/`, 40 HPROFs) & Vault Deletion**
   - Across 5 cohorts on API 29 Mi A2 and API 35 ATD, 0 strongly rooted synthetic matches were found at disposal/deletion and terminal checkpoints. Unrooted terminal matches (and baseline `vaultdelete` matches) remain with unknown origin; byte zeroization and native/WAL/physical-media erasure are not established. `U-VAULT-ITEM-MUTABLE-OWNER-001` is `Accepted with limitations` for the synthetic `VaultService` (`VaultRepositoryImpl`) + `VaultItem.clearMemory()` repository delete cohort (`VaultViewModel` deletion orchestration remains unexercised by that cohort).

7. **54-Row Report-Presence Crosswalk & Remaining Concerns**
   - Of the 54 unique basename leads in `t168-reviewer-report-name-candidates-2456a225-20261206/`, `53` have relevant passing JUnit reports in `24f1564c` (`Accepted with limitations`), while `U-CORE-BUILDVARIANT-IOS-001` (`iosMain`) remains `Unresolved` because `BuildVariantTest` ran on `testAndroidHostTest` (Android JVM), not iOS.
   - Removed `:core:bluetooth` proof passed coverage verification; active `:feature:fido2` BLE/HID host tests are `Accepted with limitations` for host scope, while the 3 excluded BLE device stress tests (`fido2-not-tests.txt`) and live CTAP2/HID ceremonies remain `Unresolved`.
   - `t168-filter-cleanup-postcheck-2456a225-20261206/` found the staged `/data/local/tmp` file absent and `com.chimali.fido2.test` not installed in a later check, but capture-time private-path cleanup remains `Unverified`.

## Release-Blocking / Unresolved Items

- **206 `Unresolved` inventory rows** lacking candidate-bound runtime, heap, or test evidence (including `U-CORE-BUILDVARIANT-IOS-001`, `iosMain`, excluded BLE device stress tests, removed-path rows, and `U-SEC-MASTER-SEED-PROVIDER-API-001`).
- **Clipboard persistence on process death:** Ordinary process termination retains synthetic markers past 30s; force-stop cleanup is `Unverified`.
- **Unverified production & integration gates:** `promotion_eligible: false` (`TransformedTargetComparisonOnly`), `integration: Unverified`, `shrunkDebug` disables R8 optimization/obfuscation, capture-time `run-as` filter cleanup unconfirmed, and no byte-level zeroization or physical storage-erasure proof.
