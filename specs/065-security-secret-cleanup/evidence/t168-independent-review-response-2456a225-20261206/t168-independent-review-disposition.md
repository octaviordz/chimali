# Independent Security Review Disposition — Candidate 2456a225

## Reviewer Identity & Independence

- **Reviewer / Role:** Antigravity (Independent Security Reviewer)
- **Independence Statement:** Independent reviewer with no authorship of candidate `2456a225`, the trusted coverage harness `72d7c2a3`, the inventory refresh, or the supplemental heap/clipboard/process-restart/DI evidence. All dispositions were derived directly from the verified `2456a225` packet, exact-candidate source hashes, JUnit XML reports, and verified runtime supplements. Earlier dispositions from `01b1d8a`, `2cf0a99`, `9321715`, `2553af2`, or `e3ea020` were not carried forward.
- **Review Date:** `2026-12-06`

## Exact Candidate & Capture Identity

- **Repository:** `octaviordz/Chimali`
- **Candidate Commit / Tree:** `2456a2254ef597ccd63e5e34af9626a04c869720` / `a546944d4dbb5a92c428271ab05e4ab98bbc108f`
- **Capture Run ID:** `24f1564c-3386-4f33-9bc8-99ab3c2b8b2c` (API 35 AOSP ATD, `emulator-5554`)
- **Trusted Harness Commit / Tree:** `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`
- **Original Protected Target (`origin/main`):** `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- **Published Transformed Comparison Target (AGP 9.5.1):** `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c` (accepted target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`)

## Overall Disposition

- **Overall Disposition:** **Pending (Not approved for integration or release)**
- **T168 Status:** Remains **Open**
- **Row Totals by Disposition (348 rows in `t168-independent-review-response-completed.csv`):**
  - `Accepted with limitations`: **142**
  - `Unresolved`: **206**
  - Total: **348** (0 blank reviewer fields)

## Rationale & Accepted Limitations

1. **Packet & Supplement Verification:** `verify-candidate-packet.py` (`3,667` capture artifacts, `348` rows, `0` errors), `verify-candidate-source-inventory.py` (`731` files, `637` usages, `0` errors), `verify-runtime-supplements.py` (`40` heap dumps / `42` files, `16` clipboard observations / `19` files, restricted raw bindings verified), and all 4 sibling follow-up verifiers (`t168-clipboard-di-wiring-review-2456a225-20261206`, `t168-process-restart-followup-2456a225-20261206`, `t168-process-restart-api29-followup-2456a225-20261206`, `t168-reviewer-report-name-candidates-2456a225-20261206`) passed with exit code `0`.
2. **Comparison Status:** `canonical-comparison/decision.json` reports `TransformedTargetComparisonOnly`, `collection: Complete`, `tests: Passed` (`305` suites, `1,947` cases: `1,943` passed, `4` optional skips in `LeakCanaryMnemonicOwnerTest`, `0` failures/errors), `floors: Passed` (`68.328%` repository instruction coverage vs `50%` floor), `comparison: Compatible`, `regression: Passed`, `promotion_eligible: false`, `publication: Pending`, and `integration: Unverified`.
3. **Narrowly Supported Rows (`142`):**
   - `74` active rows with direct `matching_suite_count > 0` in `24f1564c` (including `U-CONSENT-SQL-001`, `U-RP-SCHEMA-001`, `U-FIDO-RP-STATISTICS-QUERY-REMOVAL-001`, `U-PASSKEY-SCHEMA-001` via `SensitiveSqlDelightQueriesTest` 3/3 passed; and `U-FIDO-CREDENTIAL-REPOSITORY-API-OWNER-001` via interface-typed `CredentialRepositoryImplTest` 15/15 passed).
   - `53` of `54` rows in `t168-reviewer-report-name-candidates-2456a225-20261206/` with relevant exact-candidate JUnit XML reports in `24f1564c` (excluding `U-CORE-BUILDVARIANT-IOS-001`, which remains `Unresolved`).
   - `U-APP-CLIPBOARD-DI-001` (`t168-clipboard-di-wiring-review-2456a225-20261206/`: production Koin DI binding & module-order resolution only).
   - `U-APP-PROCESS-RESTART-TEST-001` (`t168-process-restart-followup-2456a225-20261206/` & `t168-process-restart-api29-followup-2456a225-20261206/`: synthetic credential persistence & assertion signing across process restart in `shrunkDebug` on API 35 ATD & physical Mi A2 API 29).
   - `4` `clipboardAudit` rows (`clipboard-api29-api35-20261206/`, `16` synthetic observations) and `9` additional `heapAudit`-only rows (`heap-api29-api35-20261206/`, `40` HPROFs across 5 cohorts on API 29 & API 35).
4. **Unresolved Rows (`206`):** `203` rows with `matching_suite_count = 0` and no direct candidate-bound runtime/heap/supplement evidence (including `U-CORE-BUILDVARIANT-IOS-001`, `iosMain`, and the 3 excluded BLE device stress tests in `fido2-not-tests.txt`), `2` removed source paths (`HmacSecretProcessor.kt`, `CredentialListScrollBenchmark.kt`), and `1` partial-interface row (`U-SEC-MASTER-SEED-PROVIDER-API-001`).
5. **Accepted Limitations:** Ordinary `am kill` retains synthetic clipboard markers past 30s on both devices; `am force-stop` is `Unverified`; API 29 locked-sleep attempt 1 and API 35 replacement attempt 1 are `Unverified` (separate retries passed; owner-authorized post-test clear receipt is not automatic-clear evidence); unrooted terminal (and baseline `vaultdelete`) heap matches remain and byte zeroization/WAL/native/physical-media erasure are unverified; `shrunkDebug` disables R8 optimization/obfuscation; capture-time `run-as` test-filter cleanup remains `Unverified` despite the later read-only post-check (`t168-filter-cleanup-postcheck-2456a225-20261206/`); live HID, iOS, OEM breadth, and hosted integration remain unverified.
