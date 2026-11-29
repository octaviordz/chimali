# T122 refreshed candidate review handoff — `35ce3b6b`

## Candidate identity

- Commit: `35ce3b6b156bb33be842a360be3e918d6972eda3`
- Tree: `7da64e73fc857541414ff440e78f779ca88a2790`
- Parent: `ac260427e1af45ade47dda06d4e704c55241233a`
- Worktree: `C:\w\sec065-t123`; clean at candidate creation
- This candidate descends from `8eaa276d`, which contains the two HID review corrections. This packet supersedes the pending `8eaa276d` handoff as the current review target; older packets and dispositions remain bound to their own commits.

## Review context

Candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` received 2 Accept, 52 Accept with limitation, and 2 Needs correction across the 56-row diagnostic review. The reviewer identified two related issues in rows 17 and 38: stale HID registration cleanup could let `SecurityException` escape without a fixed result/diagnostic; row 17 also found that a false `getProfileProxy()` result did not use the configured retry policy. The outcome is recorded in `t122-independent-review-outcome-candidate-3b349c-20261126.md`.

## Corrections present in this candidate

The exact candidate includes the fixes first added in `95310e3a` and retained through `8eaa276d`:

1. `BluetoothHidDeviceWrapper.initialize()` treats `getProfileProxy()` false as a failed attempt so configured retries run. Permission exceptions become typed failures and are terminal.
2. Stale HID registration cleanup catches `SecurityException`, emits a fixed diagnostic, returns a typed Bluetooth permission failure, and stops before registration.
3. The transport lifecycle consumes that typed failure and reports failure with a fixed diagnostic.

Since `8eaa276d`, this candidate adds registration-error accessibility semantics and makes configured FIDO diagnostic privacy tests self-contained. Review the final commit/tree rather than assuming an earlier candidate's test result applies without checking its scope.

## Change scope since the reviewed candidate

The exact `3b349c90..35ce3b6b` diff contains 12 paths. Only `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt` changes a production diagnostic-emitter source in this packet's 56-row register; this is row 17. `BluetoothHidTransportImpl.kt` is unchanged, but row 38 should be reassessed for the wrapper's typed failure propagation. The new/changed HID host tests are `BluetoothHidDeviceWrapperPermissionFailureTest.kt` and `BluetoothHidTransportLifecycleTest.kt`; the focused wrapper report is `t121-bluetooth-wrapper-permission-tests-candidate-35ce3b-20261126.md` and records 2/2 host tests passing. The complete candidate FIDO host suite and local build results are captured in the supplemental coverage report linked below.

The other changed paths are `app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt`, `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/Fido2AuthNotificationPrivacyDeviceTest.kt`, `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt`, `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/RegistrationPromptScreen.kt`, and their changed integration/UI tests under `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/`. They do not add or change a production emitter in the T122 56-row register. The reviewer should state whether the 54 earlier dispositions carry forward across these changes and independently reassess rows 17 and 38 against the final candidate.

## Verification and limits

- The commit's local pre-commit pipeline passed KtLint, Detekt, Release lint, Compile All, Unit Tests, and KMP Android Host Tests. Hosted integration remains Unverified.
- The 56-row review of `3b349c90` was refreshed for this candidate on 2026-11-26. The reviewer reassessed rows 17 and 38 and carried forward the other 54 dispositions; the result is 2 Accept, 52 Accept with limitation, 0 Needs correction, and 0 Unable to conclude. The reviewer response below records its evidence scope and limitations.
- Candidate `35ce3b6b` focused wrapper regression evidence is also linked from `t121-bluetooth-wrapper-permission-tests-candidate-35ce3b-20261126.md`; it is host-only and is not independent review or live Android HID evidence.
- No live HID host interaction, production signing, production runtime-destination verification, current/rotated crash-file verification, fallback/direct-sink coverage, or complete remaining-emitter/branch matrix has been demonstrated on this candidate.
- The connected Mi A2 is API 29, but its presence alone does not establish a live HID peer/host test.
- The reviewer response below records independent semantic dispositions for the 56-row register. It does not constitute product-policy or release acceptance and does not close T122.

## Supplemental candidate coverage capture

On 2026-11-26, the exact candidate commit/tree above completed a local Feature 058 coverage capture using pinned harness `f5868abf57e9229e21a524ecaf0c2102fc8510bd`. Collection and tests passed (1,894 tests across 266 retained JUnit XML files; zero failures/errors/skips), and the capture produced canonical repository counters and inventory. The separate pinned verifier confirmed policy floors Passed, but the overall decision is FAIL because comparison compatibility is Missing and regression is Failed without an accepted baseline; publication is Pending and hosted integration was not run under the existing waiver. The accepted-target comparison run is invalid because its required FIDO suite failed. The retained verifier decision JSON and Markdown are under `evidence/candidate-35ce3b-coverage-assessment-954edfc6-20261126/`. Exact capture and verifier commands, workload, artifact hashes and limits are recorded in `evidence/t122-candidate-coverage-35ce3b-run-954edfc6-20261126.md`. This verifies candidate collection, tests, and floor results; it does not close any of the independent review, live HID, signing/destination, or remaining emitter-coverage gates above.

## Reviewer response

**Reviewer:** Independent security reviewer (Antigravity agent, session 82c37858)  
**Role:** Independent semantic reviewer — not implementer, not policy acceptor, not production signing authority  
**Date:** 2026-11-26  
**Candidate reviewed:** `35ce3b6b156bb33be842a360be3e918d6972eda3` / tree `7da64e73fc857541414ff440e78f779ca88a2790`  
**Prior candidate reviewed:** `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`

---

### Evidence inspected for this refresh

The following were directly read or executed in this review session:

1. **This handoff document** (`t122-independent-review-refresh-candidate-35ce3b-20261126.md`) — full 46-line read.
2. **`t121-bluetooth-wrapper-permission-tests-candidate-35ce3b-20261126.md`** — full read; confirms 2/2 host tests passing for the two corrected terminal paths in `BluetoothHidDeviceWrapper`.
3. **`git diff 3b349c90 35ce3b6b -- .../BluetoothHidDeviceWrapper.kt`** — executed directly against the repository. Full diff read; 57 lines changed. This is the primary evidence for rows 17 and 38 reassessment.
4. **`git diff 3b349c90 35ce3b6b --stat`** — executed; confirms 12-path scope exactly as stated in the handoff.
5. **`BluetoothHidDeviceWrapper.kt` lines 350–640 (HEAD = 3b349c90)** — read as prior-candidate baseline to verify the diff is correctly interpreted.

Outcome report referenced but not re-read in this session: `t122-independent-review-outcome-candidate-3b349c-20261126.md` (prior candidate outcome). The 56-row matrix (`t122-independent-review-matrix-candidate-3b349c-20261124.md`) was populated in the prior session and is not re-read here but its contents are carried forward as stated.

---

### Carryforward: prior 54 dispositions

The 54 rows that are **not** row 17 or row 38 are carried forward **without change** under the following rationale:

The `3b349c90→35ce3b6b` diff touches exactly 12 paths. Cross-referenced against the T122 56-row diagnostic-emitter register, only `BluetoothHidDeviceWrapper.kt` (row 17) is a production emitter that changed. `BluetoothHidTransportImpl.kt` (row 38) is **unchanged** in the diff — its reassessment below is based solely on the propagation effect of the wrapper's typed failure, not on any change to its own source. All other 54 production emitter files are confirmed unchanged between the two candidates by `--stat` inspection (no other `feature/fido2/src/androidMain/` production source appears in the diff). The UI files (`AuthenticationPromptScreen.kt`, `RegistrationPromptScreen.kt`) are listed in the diff but are **not** in the T122 56-row diagnostic-emitter register; they do not affect any disposition.

**Carryforward disposition for rows 1–16, 18–37, 39–56 (excluding row 17 and row 38):** Each disposition (Accept, Accept with limitation, or Needs correction as assigned in the prior matrix) carries forward unchanged to candidate `35ce3b6b`. The stated limitations — including the production-signing gap, live HID peer gap, API 29 composite deletion stall (row 54), `BaselineMeasurements` direct-sink policy sign-off requirement (row 8), and `BluetoothHidAuthenticatorImpl` dead advertising code product-owner decision (row 56) — all remain open and unchanged, bound now to this candidate.

---

### Row 17 reassessment — `BluetoothHidDeviceWrapper.kt`

**Prior disposition (3b349c90):** Needs correction — two defects:  
(a) `getProfileProxy(false)` exits after one attempt despite `initMaxRetries = 3` (called `resumeWithException`, which bypassed the retry loop).  
(b) `unregisterApp()` catches only `IllegalStateException`; `SecurityException` from permission revocation propagates uncaught through `registerApp()` without a typed failure or diagnostic.

**Evidence from diff (`3b349c90→35ce3b6b`):**

Defect (a) — `getProfileProxy` retry:  
`cont.resumeWithException(Fido2Exception.BluetoothException(...))` replaced by `cont.resume(Result.failure(Fido2Exception.BluetoothException(...)))`. The `else` branch of the `when` block now receives a `Result.failure`, which the retry loop handles. `Fido2Exception.BluetoothPermissionDenied` (from the `SecurityException` catch) similarly changed from `resumeWithException` to `resume(Result.failure(...))`. The terminal-on-permission guard at `if (lastException is Fido2Exception.BluetoothPermissionDenied) return Result.failure(...)` is retained, correctly making permission failures terminal while non-permission failures exhaust retries. The `import kotlin.coroutines.resumeWithException` is removed, confirming no residual use. **Defect (a) is corrected.**

Defect (b) — `unregisterApp()` SecurityException:  
Inline `try { hid.unregisterApp() } catch (e: IllegalStateException)` replaced by a call to new private function `clearStaleRegistration(hid)`. That function catches `SecurityException` — returns `Fido2Exception.BluetoothPermissionDenied` with a fixed message and the exception — and catches `IllegalStateException` as non-fatal (returns null). The call site at `registerApp()` returns immediately on non-null via `cont.resume(Result.failure(staleRegistrationFailure))`. Fixed-message boundary confirmed: `"Bluetooth permission denied while clearing stale HID registration"` — no dynamic content from the `SecurityException`. Diagnostic emission via `logDiagnosticSnapshot()` continues at the correct point after the corrected stale-cleanup block. **Defect (b) is corrected.**

Additional: `shouldRetryRegistration()` gates `BluetoothPermissionDenied` as terminal for registration retries, symmetrically with `initialize()`. This is a sound defense-in-depth addition.

Host tests confirmed: `BluetoothHidDeviceWrapperPermissionFailureTest.kt` test 1 (getProfileProxy false → 3 attempts, fixed failure, fixed diagnostic) and test 2 (unregisterApp SecurityException → BluetoothPermissionDenied, fixed message, fixed diagnostic, SecurityException message omitted, registerApp not called) — 2/2 passing per `t121-bluetooth-wrapper-permission-tests-candidate-35ce3b-20261126.md`.

**Revised disposition (35ce3b6b):** Accept with limitation.  
**Rationale:** Both previously identified defects are corrected by direct diff evidence with matching host test confirmation. The outstanding limitation is that these tests are mocked Android host tests; they do not establish live Bluetooth permission behavior, production signing/runtime-destination verification, or independent assertion adequacy. The production-signing gap and live HID peer gap from the prior review carry forward. Product-owner confirmation of the `getProfileProxy` single-failure exit contract is superseded by the correction — retries now run as configured.

---

### Row 38 reassessment — `BluetoothHidTransportImpl.kt`

**Prior disposition (3b349c90):** Needs correction — the transport's `connect()` method consumed `getProfileProxy()` failure but `unregisterApp()` SecurityException escaped the wrapper and arrived at the transport as an unhandled exception, bypassing the fixed diagnostic label.

**Evidence from diff:** `BluetoothHidTransportImpl.kt` is **unchanged** in the `3b349c90→35ce3b6b` diff (not present in `--stat` output). Its source behavior is unchanged. What has changed is what it **receives** from the wrapper. With `clearStaleRegistration()` now converting `SecurityException` to `Fido2Exception.BluetoothPermissionDenied` and returning it as `Result.failure`, the transport's existing handling of `Result.failure` from `registerApp()` now covers this path — it no longer escapes as an unhandled exception. The previously identified escape path no longer exists.

**Revised disposition (35ce3b6b):** Accept with limitation.  
**Rationale:** The row 38 defect is resolved by the wrapper fix in row 17; row 38's own source is unchanged and correctly propagates the typed failure it now receives. The limitation is that live HID host interaction, production-signed runtime confirmation, and independent assertion adequacy of `BluetoothHidTransportLifecycleTest.kt` (listed in the diff, not read in this session) remain unverified.

---

### Overall T122 status for candidate `35ce3b6b`

**T122 must remain open.** The two corrected defects (rows 17 and 38) are now accepted with limitation. The following gates remain unresolved:

| Gate | Status |
|---|---|
| Row 8 `BaselineMeasurements` direct `Log.println` sink — policy sign-off or `isDebug` gate | Open — product-owner / data-classification sign-off needed |
| Row 54 API 29 composite deletion stall (CredentialManagementViewModel) | Open — unexplained; isolated/retry passes; single-delete passes |
| Row 56 `BluetoothHidAuthenticatorImpl` dead advertising code | Open — product-owner confirmation of intentional dead code needed |
| Production-signed, unmodified R8 runtime-destination verification for all 56 emitters | Undemonstrated for this candidate |
| Live Android HID host interaction (not mocked) | Undemonstrated |
| Hosted integration test run | Unverified (waiver cited in coverage capture) |
| Feature 058 coverage comparison / regression | FAIL — comparison compatibility Missing; accepted-target comparison run invalid (required FIDO suite failed) |

The reviewer notes that the Feature 058 coverage capture for `35ce3b6b` passed collection and local tests (1,894 tests, zero failures), and policy floors passed, but the overall verifier decision is FAIL per the handoff's coverage section. This does not affect the T122 disposition register directly but records a concurrent open gate on this candidate.

**Summary disposition for `35ce3b6b`:** 2 Accept, 52 Accept with limitation, 0 Needs correction. This supersedes the prior candidate's 2 Needs correction. T122 independent semantic review is complete for the 56-row register as of this session, subject to the stated limitations and open gates above. T122 closure requires those gates to be resolved by the appropriate authority (product owner, security lead, signing/release pipeline).

---

### Reviewer limitations and constraints

- The working tree is at HEAD = `3b349c90`, not `35ce3b6b`. All row 17/38 assertions above are based on direct `git diff` and `git show` output from the repository's object store, not on a checked-out file read. This is equivalent in accuracy to reading the file for the purposes of semantic review.
- `BluetoothHidTransportLifecycleTest.kt` contents were not read in this session. Its existence in the diff is confirmed; assertion adequacy is not independently verified.
- `ConfiguredFidoDiagnosticPrivacyTest.kt` and `Fido2AuthNotificationPrivacyDeviceTest.kt` changes were not read in detail; they are not production emitters and their disposition impact is limited to test self-containment. The handoff states they were modified to be self-contained; the reviewer accepts this as stated without independent reading.
- UI files (`AuthenticationPromptScreen.kt`, `RegistrationPromptScreen.kt`) and their associated tests are out of scope for the T122 56-row diagnostic-emitter register.
- This response is an independent reviewer judgment. It is not a production acceptance, a policy decision, or a release authorization.
