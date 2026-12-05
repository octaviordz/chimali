# Independent Security Review Disposition — Candidate 2cf0a99

## Reviewer Identity & Independence

- **Reviewer / Role:** Antigravity (Independent Security Reviewer)
- **Independence Statement:** Independent reviewer with no authorship of candidate `2cf0a99`, the trusted coverage harness `72d7c2a3`, the inventory refresh, or the supplemental heap/clipboard/behavioral evidence. All dispositions were derived directly from the verified packet, exact-candidate source hashes, JUnit XML reports, and supplemental manifests. Earlier `e3ea020` dispositions were not carried forward.
- **Review Date:** `2026-12-05`

## Exact Candidate & Capture Identity

- **Repository:** `octaviordz/Chimali`
- **Candidate Commit / Tree:** `2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce` / `e31e5db2b5642527429d2e9aa5380389d98a961f`
- **Capture Run ID:** `d7160b74-d02b-4149-8a40-a119394ddae7`
- **Trusted Harness Commit / Tree:** `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`
- **Target `main` Commit / Original Tree:** `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- **Published Transformed Target Commit / Tree (AGP 9.5.1):** `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c` (run `5826020c-430c-4dc2-82cd-3bee8014a5ae`, archive commit `f882791344e10b2d378ce2cc0abcb615b4ad94d2`, bundle digest `23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f`)

## Overall Disposition

- **Overall Disposition:** **Pending (Not approved for integration or release)**
- **T168 Status:** Remains **Open**
- **Row Totals by Disposition (348 rows in `t168-independent-review-response-completed.csv`):**
  - `Accepted with limitations`: **84**
  - `Unresolved`: **264**
  - Total: **348** (0 blank reviewer fields)

## Rationale & Accepted Limitations

1. **Packet & Comparison Verification:** `verify-packet.py` (`7,094` packet files, `348` template rows, `0` errors) and `verify-candidate-source-inventory.py` (`731` files, `637` usages, `0` errors) passed. The canonical comparison (`d7160b74-d02b-4149-8a40-a119394ddae7`) reports `collection: Complete`, `tests: Passed` (`304` suites, `1,937` tests: `1,933` passed, `4` optional skips in `LeakCanaryMnemonicOwnerTest`, `0` failures/errors), `floors: Passed` (`68.294%` repository instruction coverage vs `50%` floor), `comparison: Compatible`, and `regression: Passed` (`TransformedTargetComparisonOnly`, `promotion_eligible: false`, `integration: Unverified`, `publication: Pending`).
2. **Narrowly Supported Rows (`84`):** Rows with direct exact-candidate JUnit test reports, exact-candidate `clipboardAudit` observations (`clipboard-api29-api35-20261205/`), exact-candidate `heapAudit` strong-root reachability cohorts (`heap-api29-api35-20261205/`), or `LocalProfileLifecycleTest` (`2203b068cea7`, 7 passing cases on API 35 ATD) are marked `Accepted with limitations` strictly for their tested synthetic/host scope.
3. **Unresolved Rows (`264`):** Rows with `matching_suite_count = 0` and no direct candidate-bound runtime/heap evidence (`260` rows), the `2` removed source files (`HmacSecretProcessor.kt`, `CredentialListScrollBenchmark.kt`), and `2` rows where supplemental evidence explicitly notes proxy-only or partial-interface coverage (`U-VAULT-ITEM-MUTABLE-OWNER-001`, `U-SEC-MASTER-SEED-PROVIDER-API-001`) remain `Unresolved`.
4. **Accepted Limitations:**
   - **Clipboard lifecycle:** Scheduled 30s cleanup passed on API 29 Mi A2 and API 35 ATD, but ordinary process termination left the synthetic marker past the 30s deadline on both devices, and force-stop app cleanup is `Unverified`. `ClipboardErrorTest` (`1` host test) verifies fixed messages and null causes only.
   - **Heap & erasure:** `heapAudit` (`40` HPROFs across 5 cohorts on API 29 Mi A2 and API 35 ATD) shows 0 strongly rooted synthetic matches at disposal/deletion/terminal checkpoints, but unrooted terminal matches remain with unknown origin; byte zeroization, native/keystore/OS/WAL/physical-media erasure are not established.
   - **Scope:** No production signing/R8 (`shrunkDebug` disables R8 optimization/obfuscation), no hosted integration, no live CTAP2/HID hardware ceremony, no OEM-wide coverage, and no iOS execution (`iosMain`). Post-workload `run-as` cleanup warning for an unknown temporary test package is retained as a benign cleanup limitation.
