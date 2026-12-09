# T168 independent review disposition — candidate `43aa3a9`

- **Reviewer / role:** Independent Security Reviewer (Antigravity)
- **Review date:** 2026-12-09
- **Candidate commit / tree:** `43aa3a965b52057f4b89d10d092785c314a3c180` / `285b69ea6f8b88d1d412057e5ca4cb12207ce085`
- **Capture run:** `0d762fd6-2722-493a-9675-4f605fbf42a5`
- **Prior candidate review:** `9972d843a02d1f924519e8c8f5875feb67ea22d6`
- **Overall disposition:** `Pending` (T168 remains open; `promotion_eligible: false`, `publication: Pending`, `integration: Unverified`)

## Reviewer record

- **Carry-forward main rows:** `Accept carry-forward` for all 331 rows in `carry-forward-main-completed.csv` (225 `Accepted with limitations`, 106 `Unresolved`), preserving `9972d843` limitations and linking exact-`43aa3a9` `supplemental-clipboard-process-term-api29/` (7 rows) and `supplemental-heap-api29-api35/` (8 rows).
- **Focused reassessment:** Completed all 17 rows in `reassessment-completed.csv` (**11** `Accepted with limitations` [8 upgraded from `Unresolved`, 3 retained with updated `43aa3a9` tests/heap], **6** `Unresolved`).
  - **Upgraded (`Unresolved` -> `Accepted with limitations`, 8):** `U-APP-MANIFEST-PERMISSIONS-001`, `U-FIDO-ANDROID-MANIFEST-PERMISSIONS-001` (`AndroidManifestPermissionPolicyTest` 3/3 + `maxSdkVersion="30"` / removed `ACCESS_COARSE_LOCATION`), `U-FIDO-ANDROID-LOG-LOCK-OWNER-001`, `U-FIDO-PLATFORM-LOCK-CONTRACT-OWNER-001` (`PlatformLockOwnershipTest` 4/4), `U-FIDO-PASSKEY-EVENT-DECODE-OWNER-001` (`PasskeyEventStorageOwnershipTest` 24/24), and `U-VAULT-CARD-DETAIL-RENDER-001`, `U-VAULT-NOTE-DETAIL-RENDER-001`, `U-VAULT-PASSWORD-DETAIL-RENDER-001` (`SensitiveDetailScreenDisposalTest` 6/6 on Mi A2 API 29 and 6/6 on API 35 ATD + `supplemental-heap-api29-api35`).
  - **Retained `Accepted with limitations` with refreshed `43aa3a9` evidence (3):** `U-APP-MANIFEST-BACKUP-001`, `U-SEED-DERIVE-001`, `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`.
  - **Retained `Unresolved` (6):** `U-PREF-MODEL-001` (`toString()` redaction added and `UserPreferencesSerializerTest` 9/9 passed, but `encryptedWalletSeed` remains an immutable `String` without proven storage/heap erasure) and 5 interface/API contract rows (`U-CORE-DOMAIN-AGGREGATE-SERVICE-CONTRACT-001`, `U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001`, `U-CORE-DOMAIN-SNAPSHOT-REPOSITORY-CONTRACT-001`, `U-SEC-MASTER-SEED-GENERATOR-API-001`, `U-SEC-MASTER-SEED-PROVIDER-API-001`) whose host tests exercise concrete implementations without proving the general interface contract across all implementations/environments.
- **Combined 348-row tally:** **236** `Accepted with limitations`, **112** `Unresolved`.
- **Removed legacy Passkey rows:** `Accept carry-forward` (`Accepted with limitations`) for all 6 rows in `carry-forward-removals-completed.csv` (`REMOVED_FROM_CANDIDATE`, active passkey handling remains in `feature/fido2`).
- **Accepted limitations:**
  - `supplemental-clipboard-process-term-api29/`: after ordinary `am kill` past 30s on Mi A2 API 29 and API 35 ATD, the sensitive-flagged clipboard marker remained present with no target terminal cleanup outcome until observer cleanup.
  - `supplemental-heap-api29-api35/`: 40 HPROFs across 5 cohorts × API 29 & API 35 show 0 strongly rooted target matches post-disposal/deletion/terminal with positive controls rooted, but unrooted target matches remain with unknown origin; no byte-level zeroization, ART/native/provider/OS erasure, or WAL/physical-media erasure is established.
  - `supplemental-vault-detail-api35/` and `supplemental-vault-detail-api29-api35/`: separate debug instrumentation runs outside canonical capture `0d762fd6` on two devices with synthetic data; no IME/provider/R8 proof.
  - `:core:bluetooth` remains `RemovedFromCandidate`; 112 rows remain `Unresolved`; production signing/R8 and `app-shrunkDebug.apk` prior-checkout hash mismatch remain unwaived.

## Candidate comparison status

The comparison against accepted target run `5826020c-430c-4dc2-82cd-3bee8014a5ae` (target `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tested tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`, AGP 9.5.1) is `TransformedTargetComparisonOnly`: comparison, floors, regression, and compatibility passed; `promotion_eligible` is `false`; `publication` is `Pending`; `integration` is `Unverified`. This does not establish release readiness.

T168 remains open.
