# T161 Independent Review Handoff — Candidate 00dfb94

## Review target

- Exact commit: `00dfb94b8cbf41214b93302b99f5924e2cc34a38`.
- Exact tree: `1ff8840a2709104eae2eb42a68e91d25304881c3`.
- Parent: `5148c8b581237b4484b272d2a0bcdb772b031875`.
- The local candidate was frozen after restoring the prior review's requested source/build fixes and including T159/T160. Tests below ran from a clean detached worktree at this exact commit/tree.

## Materials for the reviewer

1. `t161-claim-map-candidate-00dfb94-20261129.md` — claim-by-claim current status and explicit limits.
2. `candidate-e703-t121-inventory-refresh-20261128/t121-independent-review-refresh-packet-candidate-e70363d9-20261128.md`, `source-inventory.json`, and `t121-independent-review-worklist.csv` — exact e703 T121 source inventory and all 638 usage rows, with the requested row review still pending. This is separate from the 732-file hash-equivalence crosswalk below.
3. `t121-independent-review-outcome-candidate-e4c64e9-20261126.md` and `t121-boundary-scope-reviewer-response-candidate-e4c64e9-20261126.md` — prior e4 reviewer dispositions and the revised 24-row boundary scope interpretation. Their commit is e4, so only dispositions for unchanged usages may be considered for carry-forward after source/hash review; they do not close T121 on e703 or 00dfb94.
4. `candidate-00dfb94-t121-source-equivalence-20261129/README.md` and `source-inventory-crosswalk.csv` — full 732-path crosswalk from the reviewed e703 inventory. Result is 731 matches and one AGP version-file change.
5. `t161-full-host-regression-candidate-00dfb94-20261129/README.md` and `SHA256SUMS.txt` — exact-candidate 1,504 host tests across 198 reports plus 1/1 physical API 29 diagnosticRelease Logcat privacy test. Manifest contains 199 XMLs and the README; every entry was checked.
6. `t159-historical-evidence-disposition-20261129.md` — conservative 99-finding historical evidence ledger.
7. `t159-candidate-disposition-00dfb94-20261129.md` and `t159-historical-validation-current-index-20261129.md` — exact candidate inclusion pins plus the fresh, explicitly post-candidate audit that still reports the same 99 findings.
8. `t160-validator-source-classification-20261129.md` and committed validator source `tools/security/validate-feature-065-evidence.ps1` — prior classification fix evidence; please assess that the change is present and appropriate in this exact candidate.
9. `t157-t158-validator-candidate-00dfb94-20261129.md` and `t157-t158-candidate-validation-00dfb94-20261129.md` — exact-candidate validator-source binding, provenance cases, positive probes and captured run output.
10. Prior review `t161-independent-review-response-candidate-5148c8b-20261129.md` and verification note `t161-review-record-verification-20261129.md` — findings that motivated the remediation and the disclosed old-manifest hash discrepancy.
11. Candidate's committed test code/source can be inspected directly at the exact commit. `t161-candidate-validation-00dfb94-20261129.md` records current-index validation for this exact commit: 4 candidate records, 2 narrow Passed claims, zero real-record errors, and 20/20 synthetic invalid examples rejected. This validates the evidence records and validator behavior; it is not full claim coverage or a release decision.

## Prior-review correction checks

| Prior finding | Exact-candidate implementation to inspect | Candidate-bound regression evidence |
|---|---|---|
| Direct performance Logcat output was not gated in release builds | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt`: both `Log.println` paths are inside `isDebug` checks. | `BaselineMeasurementsPrivacyTest` is in the 1,373-test FIDO2 host suite; physical `DirectFidoPerformanceLogcatPrivacyTest` passed 1/1 on Mi A2/API 29 using non-debuggable R8-minified diagnosticRelease. |
| HID stale unregister permission denial could retry or lose its typed denial | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`: stale unregister maps `SecurityException` to `BluetoothPermissionDenied`, and `shouldRetryRegistration` stops retry on that typed denial. | `BluetoothHidDeviceWrapperPermissionFailureTest` has two passing tests, including typed permission-denial/no-register behavior and retry for a false proxy request. |
| Mnemonic construction did not scope word-index clearing across phrase-construction failures | `core/security/src/androidMain/kotlin/com/chimali/core/security/impl/Bip39MasterSeedGenerator.kt`: `populateWordIndices` is separated from phrase construction and `wordIndices.fill(0)` is in `finally`. | `Bip39MasterSeedGeneratorTest` has 14 passing tests, including `entropy conversion erases partially constructed phrase when word lookup fails`; its XML is in the candidate host manifest. |

These pointers make the prior findings auditable; they do not replace independent source/assertion review or expand the host/device test scope.

## Requested independent dispositions

Please confirm reviewer independence (no authorship/material editing of remediation), verify the exact commit/tree, and record one overall T161 disposition: **Accept**, **Accept with limitations**, or **Corrections required**. In addition, record:

- Whether the requested Logcat privacy gate, Bluetooth permission-denial mapping/no-retry behavior, and mnemonic failure-path cleanup are present in this candidate and adequately covered.
- Whether the 1,504 host tests and API 29 physical test are adequately bound to this candidate, with limitations stated.
- Whether the 637 prior e4 T121 dispositions can carry forward to e703/00dfb94 for the 621 unchanged-source rows. Reassess the 16 changed existing usages and one new usage using the linked 638-row e703 worklist, their current hashes and cited assertions; the AGP version file is the one inventory hash mismatch. T121 is not closed by this carry-forward decision alone.
- Whether T122's prior e703 disposition in `t122-api29-deletion-repeat-review-candidate-e70363d9-20261128.md` and its six limitations can carry forward given app/core/feature source-tree equivalence. The prior review does not waive its documented limitations.
- T123 disposition: the e703 baseline uses AGP 9.4.1 while this candidate uses AGP 9.5.1, which changes the measurement fingerprint. Please confirm T123 is **Unverified for this candidate** until a compatible target refresh is completed; do not treat the historical e703 publication as candidate proof.
- Whether T157/T158 prior validator claims carry forward. Current-candidate validator validation is required; historical rows alone do not count.
- Whether T159/T160 implementation and evidence are present and adequate in this candidate, preserving historical finding statuses and the audit's nonzero result.
- Any remaining T161 corrections and whether the old candidate-5148 review response's full-manifest hash citation should be corrected in a reviewer-authored erratum. The exact full-host manifest hash for the old candidate is `026135406ee2205030e59caf71f06e943ca9a207b2bea2d1e7303734702c12e2`; `cb327d98...` identifies a different five-report bundle.

## Limits to retain

The prior e703 T122 disposition retained six specific limitations: (1) live Bluetooth HID ceremony is unverified; (2) production signing/R8 behavior is unverified; (3) other OEM/runtime destinations are untested; (4) five suite-name rows remain unmatched and hosted execution remains waived/Unverified; (5) the original one-in-five API 29 deletion timeout remains unexplained; and (6) T123 baseline publication was still open at that review. For 00dfb94, T123 is additionally Unverified because the AGP 9.5.1 measurement fingerprint differs from the published e703 AGP 9.4.1 baseline. The API 28 physical cohort remains waived, not tested. The current host/device evidence does not establish heap-erasure proof, overall release acceptance, or production readiness.

## Reviewer record

Reviewer name/role: Independent Security Reviewer (Antigravity)  
Review date: 2026-11-29  
Independence statement: Confirmed — I did not author or materially edit the remediation under review.  
Exact commit/tree independently verified: `00dfb94b8cbf41214b93302b99f5924e2cc34a38` / tree `1ff8840a2709104eae2eb42a68e91d25304881c3` (parent `5148c8b581237b4484b272d2a0bcdb772b031875`; non-`specs/` diff against `e70363d947cf8245d59dd750fe6294daf93f0a21` touches only `docs/security/data-classification.md`, `gradle/libs.versions.toml`, `tools/coverage/*`, `tools/hdk-coverage.init.gradle`, and `tools/security/validate-feature-065-evidence.ps1` — zero `app/`, `core/`, or `feature/` source/test diffs).  
Overall disposition: **Accept with limitations**  
T121/T122/T123/T157–T160 dispositions and limitations:
- **Prior-review code/test fixes (all 3 verified present and covered within host/device scope)**:
  - `BaselineMeasurements.kt`: both `Log.println` paths are gated inside `if (isDebug)`; covered by `BaselineMeasurementsPrivacyTest` (in 1,373-test FIDO2 host suite) and `DirectFidoPerformanceLogcatPrivacyTest` (1/1 passed on physical Mi A2 / API 29 `diagnosticRelease`, serial `2ac6876`, dev-signed R8-minified).
  - `BluetoothHidDeviceWrapper.kt`: `clearStaleRegistration` maps `SecurityException` to `Fido2Exception.BluetoothPermissionDenied` and `shouldRetryRegistration` halts retries on `BluetoothPermissionDenied`; covered by `BluetoothHidDeviceWrapperPermissionFailureTest` (2/2 host tests).
  - `Bip39MasterSeedGenerator.kt`: `populateWordIndices` is separated from `mnemonicFromIndices` with `wordIndices.fill(0)` in `finally`; covered by `Bip39MasterSeedGeneratorTest` (14/14 host tests, including failure-path phrase erasure).
- **Host & API 29 device evidence**: Adequately bound to `00dfb94` / `1ff8840a` (1,504 host tests across 198 XML reports: `:core:security:testAndroidHostTest` 75/13, `:core:data:testDebugUnitTest` 56/9, `:feature:fido2:testAndroidHostTest` 1,373/176; plus 1/1 Mi A2 API 29 `diagnosticRelease` XML; all with 0 failures/errors/skips). Retains dev-signing, single-device, and three-module host-scope limits.
- **T121**: **Accept with limitations (carry-forward)** — 731/732 source-inventory hashes match `e70363d9` (sole difference is `gradle/libs.versions.toml` AGP `9.4.1` -> `9.5.1`, which does not alter Kotlin/Java/XML/SQL source usages). All 638 `e70363d9` row dispositions (621 unchanged from `e4c64e9`, 16 changed, 1 new `U-CORE-VAULT-STATE-OWNERSHIP-TEST-001`, plus `RoutineCoverageExcluded.kt` as `No relevant usage / Accept`) carry forward as `Accept with limitation`. T121 itself remains open; retains the 347 unresolved historical outcome-gap statuses, provider/JCA/ICU/native copies, ART/JVM heap erasure, production-signed release builds, SystemUI/lock-screen/OEM behaviors, and dedicated out-of-band `@RoutineCoverageExcluded` runs.
- **T122**: **Complete with limitations (carry-forward)** — `app/`, `core/`, and `feature/` source trees are identical to `e70363d9`, and `00dfb94` adds physical API 29 `diagnosticRelease` `DirectFidoPerformanceLogcatPrivacyTest` 1/1 verification. Carries forward `t122-api29-deletion-repeat-review-candidate-e70363d9-20261128.md` (`Complete with limitations`) while retaining all six documented limitations (no live Bluetooth HID ceremony, no production signing/R8, untested OEM/runtime destinations, 5 unmatched suite-name rows and waived/Unverified hosted execution, unexplained 1-in-5 API 29 deletion timeout, and open T123 baseline), plus the API 28 physical cohort waiver.
- **T123**: **Unverified for this candidate** — `00dfb94` uses AGP `9.5.1`, which changes the coverage measurement fingerprint from the published `e70363d9` AGP `9.4.1` baseline. Historical `e703` publication is not candidate proof for `00dfb94`; a compatible target refresh and publication are required.
- **T157–T158**: **Accept with limitations** — Prior `e703` rows do not carry forward, but exact-`00dfb94` validator execution (`tools/security/validate-feature-065-evidence.ps1`, SHA-256 `c2f67d27b423512683d1b6c9f119126109238ddedfd55175b2e89fec13e9033a`) passes 20/20 synthetic negative examples, positive probes, and 0 real-record errors (`t157-t158-candidate-validation-00dfb94-20261129.md`, `t161-candidate-validation-00dfb94-20261129.md`). Scoped to evidence-index validation only, not product behavior or release acceptance.
- **T159**: **Accept with limitations** — `t159-historical-evidence-disposition-20261129.md` and `evidence-validation.md` (1,068 records, 99 findings: 47 digest mismatches, 41 controller-provenance, 11 inaccessible) are committed in `00dfb94` with original pins/statuses preserved and no historical result upgraded; post-handoff working-index audit (`t159-historical-validation-current-index-20261129.md`) confirms all 99 findings remain nonzero.
- **T160**: **Accept with limitations** — Validator classification fix is committed in `00dfb94` (`c2f67d27...`), requiring a leading JSON object before scanning JSON-member syntax and verifying self-supporting-evidence acceptance alongside malformed/oversized/mislabeled controller rejection.

Findings and required follow-up:
1. **No blocking code/security defects found in `00dfb94` within the reviewed T161 scope**; all three `5148c8b` corrections are verified present and tested.
2. **T123 refresh required**: Run and publish a compatible AGP `9.5.1` coverage target refresh before claiming T123 for `00dfb94`.
3. **Prior `5148c8b` review record erratum**: Issued a reviewer erratum in `t161-independent-review-response-candidate-5148c8b-20261129.md` correcting the 197-report full-host manifest SHA-256 from `cb327d98a44efdb066f148dde856c8dac42cd9394ee7d2bfa7f43bf20df936c0` (the 5-report focused bundle) to `026135406ee2205030e59caf71f06e943ca9a207b2bea2d1e7303734702c12e2`.
4. **Release readiness**: Overall release acceptance is **not** established; production signing/R8, live Bluetooth HID ceremony, untested OEM/runtime destinations, heap-erasure proof, and T123 remain open.

The independent reviewer recorded **Accept with limitations** for candidate `00dfb94b8cbf41214b93302b99f5924e2cc34a38` / tree `1ff8840a2709104eae2eb42a68e91d25304881c3`. T161 reconciliation is complete with those limitations; T121 remains open, T123 remains Unverified for this candidate pending a compatible AGP 9.5.1 target refresh, and overall release acceptance is not established.
