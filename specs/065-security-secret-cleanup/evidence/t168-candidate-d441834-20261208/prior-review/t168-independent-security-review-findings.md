# Independent Security Review Findings — Candidate a06cf640

- **Candidate:** `a06cf6400fae57c991cbf2a4be97ded66fce269f` (tree `aeed8e59a53375f9da513773564584bb4ac2cd26`)
- **Capture Run:** `4fb9a9c4-3022-42bf-a643-c39ee818afc4`
- **Review Date:** `2026-12-06`
- **Reviewer:** Antigravity (Independent Security Reviewer)

## Findings by Reassessment Area

1. **VaultViewModel Deletion Heap Follow-Up (`heap-vaultviewmodel-delete-a06cf640-20261206/`)**
   - `LeakCanaryMnemonicOwnerTest#vaultViewModelDeleteClearsSyntheticListedItemOwners` passed `1/1` on physical API 29 Mi A2 and API 35 ATD using the real `VaultViewModel` and `VaultService` (`VaultRepositoryImpl`) Koin binding, clearing title, payload, and CRDT buffers before the deleted checkpoint. All 3 target marker types had `0` strongly rooted matches post-delete and at terminal (positive control rooted in all 8 HPROFs).
   - `U-APP-MNEMONIC-LEAK-TEST-001`, `U-VAULT-LIST-STATE-OWNER-001`, `U-VAULT-ITEM-MUTABLE-OWNER-001`, and `U-VAULT-REPOSITORY-READ-OWNER-001` are `Accepted with limitations` for this synthetic `heapAudit` scope; unrooted terminal matches (unknown origin), production R8/signing, and DB/WAL/native/physical-media erasure remain unverified.

2. **Clipboard Force-Stop Follow-Up (`clipboard-force-stop-api29-api35-20261206/`)**
   - Both physical API 29 Mi A2 and API 35 ATD waited past the 30-second deadline after `am force-stop` and observed the sensitive synthetic marker still present, with no app terminal cleanup outcome (`Unverified`). The separate observer then cleared the marker and audit packages were uninstalled. Automatic clipboard cleanup after force-stop is **not** established.

3. **Direct FIDO Logcat & Configured Writers (`diagnostic-logcat-api29-api35-20261207/`, `configured-writers-api29-api35-20261207/`)**
   - `BaselineMeasurements` direct sink tests (`6/6` across API 29 & API 35, including startup-permission warning helper) and `ConfiguredFidoDiagnosticPrivacyTest` (`8/8` across `diagnosticDebug` & `diagnosticRelease` on API 29 & API 35) passed. `U-APP-DIAG-DIRECT-SINK-DEBUG-001`, `U-APP-DIAG-DIRECT-SINK-TEST-001`, `U-FIDO-PERF-DIRECT-LOG-OWNER-001`, `U-FIDO-LOG-WRITER-001`, `U-FIDO-LOG-WRITER-002`, and `U-FIDO-ANDROID-LOG-DIRECTORY-OWNER-001` are `Accepted with limitations`; `diagnosticRelease` uses `devRelease` signing and diagnostic-only R8 keep rules, not production release R8/signing.

4. **LocalProfile, FIDO BLE Security, Clipboard DI & Wallet Trim Supplements**
   - `local-profile-device-api29-api35-20261207/`: `LocalProfileLifecycleTest` passed `7/7` on both physical API 29 Mi A2 and API 35 ATD (`U-FIDO-LOCAL-PROFILE-DB-TEST-001` `Accepted with limitations`; DB/WAL/native/physical erasure and production R8 unverified).
   - `fido-ble-security-api29-20261207/`: `FidoBleSecurityDeviceTest` passed `4/4` on physical API 29 Mi A2 (plus `4/4` in API 35 capture); supports local GATT MITM permissions and unpaired-write rejection, not paired remote authenticator or live FIDO BLE ceremony.
   - `clipboard-di-api29-api35-20261207/`: `U-CLIP-DI-001` and `U-APP-DIAGNOSTIC-VAULT-R8-001` `Accepted with limitations` for Koin DI binding/module-order resolution and `devRelease`-signed diagnostic R8 seam only.
   - `wallet-trim-api29-api35-20261207/`: `U-WALLET-TRIM-CALLBACK-TEST-001` `Accepted with limitations` for direct `onTrimMemory` callback fencing on API 29 & API 35 (not OS-delivered pressure or heap zeroization).

5. **Moved/Replaced Paths, Inventory Reconciliation & Navigation Aids**
   - `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` (moved to `macrobenchmark/src/main/...`) and `U-FIDO-HMAC-PROCESSOR-OWNER-001` (replaced by `CredentialBoundHmacDeriver.kt`) remain `Unresolved` because `candidate_source_sha256` is empty at the historical paths and the replacement/moved paths do not resolve the historical claims.
   - `prior-review-crosswalk-2456-to-a06-20261207/` and `verify-candidate-inventory-rationales.py` verified 25 reconciled file rationales and 1 changed source hash (`U-APP-MNEMONIC-LEAK-TEST-001`).
   - Of `54` report-name leads, `53` are `Accepted with limitations` and `U-CORE-BUILDVARIANT-IOS-001` remains `Unresolved`. Of `48` source-reference leads, `41` are `Accepted with limitations` and `7` incidental leads (`U-FIDO-RESET-HANDLER-OWNER-001`, `U-FIDO-LEGACY-SERVICE-API-OWNER-001`, `U-FIDO-PAIRED-HOST-SAVE-001`, `U-VAULT-CARD-DRAFT-OWNER-001`, `U-VAULT-NOTE-DRAFT-OWNER-001`, `U-VAULT-PASSWORD-DRAFT-OWNER-001`, `U-VAULT-LABEL-UI-MODEL-001`) remain `Unresolved`.

## Release-Blocking / Unresolved Items

- **172 `Unresolved` inventory rows** lacking candidate-bound runtime, heap, or test evidence (including `iosMain`, excluded BLE device stress tests, `U-SEC-MASTER-SEED-PROVIDER-API-001`, moved/replaced paths, and `7` incidental source-reference leads).
- **Clipboard persistence on force-stop:** Sensitive synthetic marker remained past 30s on both API 29 and API 35 with no app terminal outcome (`Unverified`).
- **Unverified production & integration gates:** `promotion_eligible: false` (`TransformedTargetComparisonOnly`), `integration: Unverified`, `diagnosticRelease` is `devRelease`-signed (not production R8/signing), capture-time `run-as` filter cleanup remains `Unverified`, and no byte-level zeroization or physical storage-erasure proof.
