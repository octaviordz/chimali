# Independent Security Review Disposition — Candidate d16d1526

## Reviewer Identity & Independence

- **Reviewer / Role:** Antigravity (Independent Security Reviewer)
- **Independence Statement:** Independent reviewer with no authorship of candidate `d16d1526`, the `app/build.gradle.kts` release-signing change, the trusted coverage harness `72d7c2a3`, or the supplemental runtime/heap/navigation evidence. All dispositions were derived directly from the verified `d16d1526` packet (`verify-packet.py` passed with `3,752` files, `0` errors), exact-candidate source hashes, JUnit XML reports, and exact-d16 runtime supplements. Earlier `a06cf640` and `2456a225` dispositions were not carried forward.
- **Review Date:** `2026-12-07`

## Exact Candidate & Capture Identity

- **Repository:** `octaviordz/Chimali`
- **Candidate Commit / Tree:** `d16d1526bbbabce5454528f84f1b8f0891486e53` / `da06f9a54bc4324f91f1e1b666e79377bb2d4c39`
- **Capture Run ID:** `3d40a43e-33b4-43fd-9bf4-a2c959488763` (API 35 AOSP ATD, `emulator-5554`)
- **Trusted Harness Commit / Tree:** `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`
- **Original Protected Target (`origin/main`):** `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- **Published Transformed Comparison Target (AGP 9.5.1):** `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c` (accepted target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`)

## Overall Disposition

- **Overall Disposition:** **Pending (Not approved for integration or release)**
- **T168 Status:** Remains **Open**
- **Row Totals by Disposition (348 rows in `t168-independent-review-response-completed.csv`):**
  - `Accepted with limitations`: **174**
  - `Unresolved`: **174**
  - Total: **348** (0 blank reviewer fields)

## Rationale & Accepted Limitations

1. **Packet & Comparison Verification:** `verify-packet.py` verified all `3,752` packet files, candidate/run/tree bindings, and all `348` blank reviewer rows (`0` errors). The canonical comparison (`canonical-comparison/decision.json`) reports `TransformedTargetComparisonOnly`, `collection: Complete`, `tests: Passed` (`305` suites, `1,947` cases: `1,942` passed, `5` optional skips in `LeakCanaryMnemonicOwnerTest` because it is a separate `heapAudit` workload, `0` failures/errors), `floors: Passed` (`68.328%` repository instruction coverage vs `50%` floor), `comparison: Compatible`, `regression: Passed`, `promotion_eligible: false`, `publication: Pending`, and `integration: Unverified`.
2. **Release Signing Delta (`app/build.gradle.kts`):** `d16d1526` removes the public Android debug keystore fallback from the `release` build type, requiring all four `CHIMALI_RELEASE_*` environment variables (`productionRelease`) and failing closed on missing/partial configuration or debug keystores (`validateProductionReleaseSigning`, verified pre-commit by `tools/security/test-release-signing-policy.ps1`). Diagnostic variants remain `devRelease`-signed. Because no production signing key was available, production-signed artifact packaging and production R8 behavior remain **Unverified**.
3. **Narrowly Supported Rows (`174`):**
   - `74` active rows with direct `matching_suite_count > 0` in `3d40a43e`.
   - `53` of `54` report-name leads (`reviewer-navigation/report-name-candidates/`, excluding `U-CORE-BUILDVARIANT-IOS-001`).
   - `41` of `48` source-reference leads (`reviewer-navigation/source-reference-candidates/`, including `U-APP-MNEMONIC-LEAK-TEST-001`, `U-FIDO-LOCAL-PROFILE-DB-TEST-001` via `local-profile-lifecycle-api29-api35-d16d1526-20261207/` 7/7 on API 29 & API 35, `U-APP-PROCESS-RESTART-TEST-001`, `U-WALLET-TRIM-CALLBACK-TEST-001`, `U-CLIP-DI-001`).
   - `U-SEC-MASTER-SEED-PROVIDER-API-001` (`reviewer-navigation/master-seed-provider-api/`, `17/17` interface-typed `WalletMasterSeedProviderTest` covering all 9 methods with mocked crypto/generator/token services and in-memory DataStore).
   - `U-APP-CLIPBOARD-DI-001` (`app-clipboard-di-api29-api35-d16d1526-20261207/`, 5/5 on API 29 & API 35, 1 direct DI case each), `U-APP-SESSION-TRIM-001` (`app-session-trim-api29-api35-d16d1526-20261207/`, 1/1 on API 29 & API 35), `U-VAULT-ITEM-MUTABLE-OWNER-001`, and `U-VAULT-REPOSITORY-READ-OWNER-001` (`heap-vaultviewmodel-delete-d16d1526-20261207/`).
4. **Unresolved Rows (`174`):** `U-PREF-PROTO-SEED-001` (`user_preferences.proto` unwired in Gradle, schema drift vs Kotlin `@ProtoNumber` fields 9-10, external consumers unruled-out), `U-CLIP-OBS-HOST-CTRL-027` & `U-CLIP-TARGET-AUDIT-ACTIVITY-001` (process termination retains marker past 30s; force-stop `Unverified`), `U-APP-DIAGNOSTIC-RELEASE-VARIANT-001` & `U-APP-HEAP-AUDIT-VARIANT-001` (`matching_suite_count = 0`; no production-signed release artifact), `2` historical removed/moved paths (`HmacSecretProcessor.kt`, `CredentialListScrollBenchmark.kt`), `U-CORE-BUILDVARIANT-IOS-001`, `7` incidental source-reference leads, and `159` unmapped `matching_suite_count = 0` rows (including `iosMain` and `fido2-not-tests.txt` excluded BLE stress tests).
5. **Accepted Limitations:** Ordinary process termination retains clipboard markers past 30s and force-stop app cleanup is `Unverified`; unrooted heap matches remain with unknown origin; byte zeroization and DB/WAL/native/provider/physical-media erasure are unverified; capture-time `run-as: unknown package: com.chimali.fido2.test` cleanup remains `Unverified`; live HID, iOS, OEM breadth, hosted integration, and production signing/R8 remain unverified.
