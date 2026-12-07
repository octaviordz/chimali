# Independent Security Review Disposition — Candidate 237200aa

## Reviewer Identity & Independence

- **Reviewer / Role:** Antigravity (Independent Security Reviewer)
- **Independence Statement:** Independent reviewer with no authorship of candidate `237200aa`, the `PairedDeviceEventCoordinator` or `PayloadCopyOwnershipTest` changes, the trusted coverage harness `72d7c2a3`, or the supplemental runtime/heap/navigation evidence. All dispositions were derived directly from the verified `237200aa` packet (`verify-packet.py` passed), exact-candidate source hashes, JUnit XML reports, and exact-`237200aa` supplements. Earlier `d16d1526`, `a06cf640`, `2456a225`, and `a86` dispositions were not carried forward.
- **Review Date:** `2026-12-07`

## Exact Candidate & Capture Identity

- **Repository:** `octaviordz/Chimali`
- **Candidate Commit / Tree:** `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`
- **Capture Run ID:** `8910af3d-9b5a-425b-8361-8f276f6748b6` (API 35 AOSP ATD, `emulator-5554`)
- **Trusted Harness Commit / Tree:** `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`
- **Original Protected Target (`origin/main`):** `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- **Published Transformed Comparison Target (AGP 9.5.1):** `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c` (accepted target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`)

## Overall Disposition

- **Overall Disposition:** **Pending (Not approved for integration or release)**
- **T168 Status:** Remains **Open**
- **Row Totals by Disposition (348 rows in `t168-independent-review-response-completed.csv`):**
  - `Accepted with limitations`: **182**
  - `Unresolved`: **166**
  - Total: **348** (0 blank reviewer fields)

## Rationale & Accepted Limitations

1. **Packet & Supplement Verification:** `verify-packet.py` and all exact-`237200a` supplement and navigation verifiers (`heap-mnemonic-owner-237200a-20261207`, `heap-passkey-owner-237200a-20261207`, `heap-vaultviewmodel-delete-237200a-20261207`, `local-profile-lifecycle-api29-api35-237200a-20261207`, `clipboard-interruption-api29-api35-237200a-20261207`, `diagnosticrelease-vault-wiring-237200a-20261207`, `app-process-restart-api29-api35-237200a-20261207`, `app-shell-overlay-api29-api35-237200a-20261207`, `bouncycastle-provider-diagnosticrelease-api35-237200a-20261207`, `hmac-secret-boundary-237200a-20261207`, `clipboard-error`, `report-name-candidates-237200a-20261207`, `source-reference-candidates-237200a-20261207`, `ambiguous-source-reference-candidates-237200a-20261207`) exited with code `0`.
2. **Comparison Status:** `8910af3d-9b5a-425b-8361-8f276f6748b6` completed `306` suites / `1,953` cases (`1,948` passed, `5` optional skips in `LeakCanaryMnemonicOwnerTest`, `0` failures/errors), `68.38%` repository instruction coverage, `TransformedTargetComparisonOnly`, `Compatible`, `Passed` regression, `promotion_eligible: false`, `publication: Pending`, `integration: Unverified`, and `:core:bluetooth` `RemovedFromCandidate`.
3. **Narrowly Supported Rows (`182`):**
   - `81` rows with direct `matching_suite_count > 0` in `8910af3d` (including `U-FIDO-PAIRED-HOST-SAVE-001` via `PairedDeviceEventCoordinatorTest`, `U-CLIP-ERROR-001` via `ClipboardErrorTest`, `U-FIDO-HMAC-PROCESSOR-OWNER-001` via `CredentialBoundHmacDeriverZeroingTest` for local PRF derivation zeroing only, `U-VAULT-PASSWORD-PAYLOAD-COPY-001`, and `U-VAULT-SECURE-NOTE-PAYLOAD-COPY-001`).
   - `2` additional `PayloadCopyOwnershipTest` (`6/6`, `988ddbaf2f26`) rows (`U-VAULT-CUSTOM-FIELD-COPY-001`, `U-VAULT-CREDIT-CARD-PAYLOAD-COPY-001`).
   - `53` of `54` report-name leads and `40` of `48` source-reference leads (with `U-FIDO-PAIRED-HOST-SAVE-001` already in the 81).
   - `6` exact-`237200a` supplemental-only rows (`U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001`, `U-APP-CLIPBOARD-DI-001`, `U-APP-PROCESS-RESTART-TEST-001`, `U-APP-SHELL-OVERLAY-001`, `U-APP-SHELL-OVERLAY-TEST-001`, `U-VAULT-ITEM-MUTABLE-OWNER-001`, `U-VAULT-REPOSITORY-READ-OWNER-001` — note `U-APP-SHELL-OVERLAY-001`/`TEST` and `U-APP-PROCESS-RESTART-TEST-001` are counted in supplements/leads without double-counting).
4. **Unresolved Rows (`166`):** `U-PREF-PROTO-SEED-001` (unwired `.proto`, schema drift), `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` (no benchmark execution in capture), `U-CORE-BUILDVARIANT-IOS-001` (`iosMain` unverified), `6` incidental source-reference leads, `U-CLIP-OBS-HOST-CTRL-027` & `U-CLIP-TARGET-AUDIT-ACTIVITY-001` (ordinary `am kill` retains marker past 30s; `force-stop` `Unverified`), and `155` unmapped `matching_suite_count = 0` rows (`iosMain`, `fido2-not-tests.txt` excluded BLE stress tests, etc.).
5. **Accepted Limitations:** Ordinary `am kill` retains clipboard markers past 30s and `force-stop` is `Unverified`; unrooted terminal heap matches remain across mnemonic/passkey/vaultdelete cohorts with unknown origin; `PayloadCopyOwnershipTest` proves only named JVM `CharArray` clearing; `diagnosticRelease` is `devRelease`-signed with diagnostic-only R8 rules; `shrunkDebug` disables R8 optimization/obfuscation; capture-time `run-as: unknown package: com.chimali.fido2.test` cleanup remains `Unverified`; live HID, iOS, OEM breadth, hosted integration, and production signing/R8 remain unverified.
