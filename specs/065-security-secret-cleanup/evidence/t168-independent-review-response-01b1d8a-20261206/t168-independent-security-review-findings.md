# Independent Security Review Findings — Candidate 01b1d8a

- **Candidate:** `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca` (tree `5e9342d1a4030efc643a985853cf1d85e5bce902`)
- **Capture Run:** `ed64c21a-7130-4c12-af91-1b949e1b8076`
- **Review Date:** `2026-12-06`
- **Reviewer:** Antigravity (Independent Security Reviewer)

## Findings by Reassessment Area

1. **Stale-Detail Dismissal Race (`VaultViewModel.kt` / `VaultDetailOwnershipTest.xml`)**
   - `VaultDetailOwnershipTest.xml` (SHA-256 `42a0e4fb9920dcd91299a0ce34b4233c3663640682a2a21b2004e06e37f68aaf`, `12/12` passed) verifies the new parameterized regression `dismissalDuringLabelLookupSkipsDecryptionAndErasesFetchedItem` for `PASSWORD`, `CREDIT_CARD`, and `NOTE`: when dismissal invalidates the request during label lookup suspension, decryption is skipped and fetched title/payload/CRDT buffers are cleared.
   - `U-VAULT-LIST-STATE-OWNER-001` is `Accepted with limitations` for this host-test scope and the `heapAudit` `vaultdetail`/`vaultpayload` cohorts; `VaultViewModel` deletion orchestration, runtime heap beyond enumerated strong roots, and production R8/signing remain unverified.

2. **Vault Deletion Heap Cohort Clarification (`U-VAULT-ITEM-MUTABLE-OWNER-001`)**
   - Reassessed against `VaultService.kt` (`54cd40e02fd9`), `VaultModule.kt`, and the `01b1d8a` `vaultdelete` heap cohort (`01b1_api29_vault_delete_20261206`, `01b1_api35_vault_delete_20261206`): the cohort binds `VaultService` to `VaultRepositoryImpl` via Koin (`vaultModule` + `coreDataModule`), exercises synthetic save/read/delete against SQLDelight, calls `VaultItem.clearMemory()` on the returned item, and records `0` strongly rooted synthetic matches at deleted/terminal checkpoints.
   - `U-VAULT-ITEM-MUTABLE-OWNER-001` is `Accepted with limitations` for this narrow repository-level synthetic cohort. Remaining limits: `matching_suite_count = 0` in the template, `VaultViewModel` deletion orchestration is not exercised by this cohort, unrooted baseline (`9/0`) and deleted/terminal (`15/0` API 29, `24/0` API 35) matches remain with unknown origin, and DB page/WAL/native/physical-media erasure are unverified.

3. **Clipboard Assertions, Process Termination & Force-Stop**
   - Six exact-candidate `clipboardAudit` observations (`clipboard-api29-api35-20261206/`) confirm scheduled 30s cleanup on API 29 Mi A2 and API 35 ATD, but **ordinary `am kill` process termination retains the synthetic marker past the 30s deadline on both devices**, and **`am force-stop` app cleanup remains `Unverified`**.
   - Unlike `2cf0a99`, `ed64c21a` does not include `ClipboardErrorTest.xml`; thus `U-CLIP-ERROR-001` (`matching_suite_count = 0`) remains `Unresolved` for this packet.

4. **Exceptional & Cancellation Cleanup Paths**
   - Specific host unit tests cover cancellation/error cleanup (e.g., `WalletMasterSeedProviderTest`, `P256ParentKeyDerivationTest`, `RequestEntityOwnershipFailureTest`, `CborCodecTest`, `VaultPasskeyWiringTest` on `shrunkDebug`, `VaultDetailOwnershipTest`). However, `264` rows lacking candidate-bound runtime or heap evidence remain `Unresolved`.

5. **Bluetooth Exception Handling & Removed `:core:bluetooth` Module**
   - The candidate capture includes a bound `:core:bluetooth` removal proof preserving published target counters and computing candidate aggregates from remaining modules. Active `:feature:fido2` BLE/HID rows with passing host tests are `Accepted with limitations` for host/contract scope only; the 3 excluded device stress tests (`fido2-not-tests.txt`) and live CTAP2/HID hardware ceremonies remain `Unresolved`.

6. **Test-Report Attribution & Inventory Accuracy**
   - `ed64c21a` recorded `304` suites / `1,944` test cases (`1,940` passed, `4` optional skips in `LeakCanaryMnemonicOwnerTest`, `0` failures/errors). Two removed-file template rows (`HmacSecretProcessor.kt`, `CredentialListScrollBenchmark.kt`) have empty `candidate_source_sha256` and remain `Unresolved`. `U-FIDO-LOCAL-PROFILE-DB-TEST-001` (`LocalProfileLifecycleTest.kt`) has `matching_suite_count = 0` and no report in `ed64c21a`, so it remains `Unresolved`.

7. **FIDO `hmac-secret` & Signed Assertions**
   - Host tests (`Ctap2Fido21FlagsTest`, `AssertionExtensionOutputProviderTest`, `GetAssertionSignedAuthenticatorDataTest`) and `AssertionExtensionOutputProvider.kt` confirm `hmac-secret` is omitted from `GetInfo` and returns no extension output while signing normal assertions. Narrowly `Accepted with limitations` for host fail-closed behavior; live CTAP2/HID interoperability is unverified.

## Release-Blocking / Unresolved Items

- **264 `Unresolved` inventory rows** lacking candidate-bound runtime, heap, or test evidence (including `U-CLIP-ERROR-001`, `U-FIDO-LOCAL-PROFILE-DB-TEST-001`, `iosMain`, excluded BLE device stress tests, removed-path rows, and `U-SEC-MASTER-SEED-PROVIDER-API-001`).
- **Clipboard persistence on process death:** Ordinary process termination retains synthetic markers past 30s; force-stop cleanup is `Unverified`.
- **Unverified production & integration gates:** `promotion_eligible: false` (`TransformedTargetComparisonOnly`), `integration: Unverified`, `shrunkDebug` disables R8 optimization/obfuscation, post-workload `run-as` test-filter cleanup unconfirmed, and no byte-level zeroization or physical storage-erasure proof.
