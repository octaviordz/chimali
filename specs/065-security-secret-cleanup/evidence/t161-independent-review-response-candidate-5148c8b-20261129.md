# T161 Independent Review Response — Candidate 5148c8b

**Review status: Completed (Corrections required).** Completed after reviewing the exact candidate commit/tree, git ancestry/diff against `e70363d9`, and all linked evidence.

## Review identity and independence

- Reviewer name/role: Independent Security Reviewer (Antigravity)
- Review date: 2026-11-29
- Independence statement: I did not author or materially edit the remediation under review: **Confirmed**
- Exact candidate commit verified: `5148c8b581237b4484b272d2a0bcdb772b031875`
- Exact candidate tree verified: `8a4c9e3e645aa5a5318e22175764cf9fda672a37`

## Materials reviewed

- [x] `t161-delivery-path-delta-e703-to-5148c8b-20261129.csv` — 66 committed changed paths and old/new Git blob IDs (SHA-256 `faf17a1dce7e7f353de82f0e648bfbeff37d685c94e844c82fc9f24829f43c2d` verified)
- [x] `t161-worktree-path-status-20261129.md` and `.csv` — staged, unstaged and untracked checkout paths (3,099 unique paths)
- [x] `t161-claim-map-head-5148c8b-20261129.md` — T121–T161 and release-readiness crosswalk
- [x] `t161-full-host-regression-head-5148-20261129.md` and its 197-report hash manifest (197-report full-host manifest SHA-256 `026135406ee2205030e59caf71f06e943ca9a207b2bea2d1e7303734702c12e2` verified; reviewer erratum 2026-11-29: the earlier citation of `cb327d98a44efdb066f148dde856c8dac42cd9394ee7d2bfa7f43bf20df936c0` refers to the separate 5-report focused-host manifest `t161-host-regression-head-5148-20261129/SHA256SUMS.txt`)
- [x] `t161-candidate-validation-head-5148c8b-20261129.md` — two candidate rows, one narrow Passed host-test claim, zero structural errors
- [x] `t161-candidate-delivery-delta-handoff-20261129.md`

## Disposition

- [x] Corrections required

Reviewer findings and rationale:

1. **Git ancestry & candidate currency**: `git merge-base` confirms `5148c8b581237b4484b272d2a0bcdb772b031875` is an ancestor of `e70363d947cf8245d59dd750fe6294daf93f0a21`. Candidate `5148c8b` omits subsequent remediation and test commits present in `e70363d`.
2. **Release Logcat privacy regression (`BaselineMeasurements.kt`)**: In `5148c8b`, `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt` calls `Log.println(Log.INFO, TAG, ...)` unconditionally without `if (isDebug)`. Because `Log.println` is not stripped by R8 `Log.v/d/i/w/e` rules, release and `diagnosticRelease` builds emit `operation=`, `operation_id=`, timing fields, and `incomplete=true reason=disconnect` to Logcat (contrary to `e70363d`, which gates both calls on `isDebug` and verifies suppression in `DirectFidoPerformanceLogcatPrivacyTest`).
3. **Bluetooth HID permission-failure handling gap (`BluetoothHidDeviceWrapper.kt`)**: `5148c8b` lacks `clearStaleRegistration`'s `SecurityException` mapping to `Fido2Exception.BluetoothPermissionDenied`, lacks `shouldRetryRegistration` to prevent retrying after permission denial, and omits `BluetoothHidDeviceWrapperPermissionFailureTest.kt`.
4. **Mnemonic cleanup scoping & failure-path test gap (`Bip39MasterSeedGenerator.kt`)**: `5148c8b` lacks the `e70363d` `populateWordIndices` / `mnemonicFromIndices` separation, inner `wordIndices.fill(0)` `finally` scoping, and deterministic `wordListLoader`/`phraseFactory` failure-cleanup tests in `Bip39MasterSeedGeneratorTest.kt`.
5. **Uncommitted remediation & uncovered modules**: T159 historical evidence dispositions and T160 validator classification fixes exist only in the dirty worktree (3,099 unique paths) outside `5148c8b`. Additionally, `5148c8b` introduces `:core:bluetooth` and wires it into `:app`, which is not covered by the three host regression tasks (`:core:security`, `:core:data`, `:feature:fido2`; 1,492 tests / 197 reports).
6. **Evidence integrity**: The delivery delta CSV, host regression manifest, and candidate validator report accurately reflect `5148c8b` and its narrow host-test scope without overclaiming release readiness.

## Claim-family dispositions

| Claim family | Reviewer disposition | Corrections/findings |
|---|---|---|
| T121 inventory and review carry-forward | Corrections required | `e70363d` inventory and review do not bind to ancestor `5148c8b`; requires refresh against current candidate tree including `:core:bluetooth`. |
| T122 diagnostic, clipboard and API 29 outcomes | Corrections required | `BaselineMeasurements.kt` in `5148c8b` emits `Log.println` unconditionally without `isDebug` gating; `e70363d` diagnostic/clipboard/API 29 evidence does not transfer. |
| T123 coverage comparison/publication | Corrections required | `e70363d` coverage target refresh and publication do not apply to `5148c8b`; `RoutineCoverageExcluded.kt` and coverage exclusions differ. |
| T157–T158 validator claims | Corrections required | Bound only to `e70363d`; must be re-established against a refreshed candidate commit. |
| T159 historical evidence disposition | Corrections required | Implementation is in the dirty worktree outside `5148c8b`; must be committed into the next candidate and re-validated. |
| T160 validator classification fix | Corrections required | Validator modification is outside `5148c8b`; must be committed into the next candidate and re-validated. |
| T161 host regression and delivery reconciliation | Accept with limitations (narrow host scope only) | 1,492 tests across 197 reports for `:core:security`, `:core:data`, and `:feature:fido2` are verified for `5148c8b` (manifest SHA-256 verified), and the 66-path delta/crosswalk accurately report gaps; does not cover `:app`, `:core:bluetooth`, device tests, or release readiness. |
| Overall release readiness | Not established by this packet | Blocked on code/security corrections above, committing T159/T160, and refreshing T121–T123 and T157–T158 on a clean candidate commit. |

## Limitations acknowledged

Confirm or amend each item:

- [x] `5148c8b` has not received the prior `e70363d` review; `5148c8b` is an ancestor of `e70363d` and omits subsequent `e70363d` security/test commits.
- [x] Host tests cover three modules only (`:core:security`, `:core:data`, `:feature:fido2`); they do not establish `:app` or `:core:bluetooth` behavior, Android UI/device, heap, production signing/R8, or live Bluetooth ceremony behavior.
- [x] T121–T123 and T157–T160 are not proven for candidate `5148c8b`; the T159/T160 edits are outside its committed tree.
- [x] This review is not overall release acceptance.

Reviewer conclusion and required follow-up:

> **Corrections required.** Do not accept candidate `5148c8b581237b4484b272d2a0bcdb772b031875` for delivery or release. Before re-submitting for T161 sign-off: (1) restore `isDebug` gating on `BaselineMeasurements.kt` `Log.println` calls and the corresponding `DirectFidoPerformanceLogcatPrivacyTest` release-suppression check; (2) restore `BluetoothHidDeviceWrapper.kt` `SecurityException` permission-denial handling and `shouldRetryRegistration` guard (with unit test coverage); (3) restore `Bip39MasterSeedGenerator.kt` scoped mnemonic cleanup and failure-path tests; (4) commit T159/T160 and all intended worktree changes into a single immutable candidate commit; and (5) refresh T121–T123, T157–T160, and host/device validation against that exact new commit/tree.
