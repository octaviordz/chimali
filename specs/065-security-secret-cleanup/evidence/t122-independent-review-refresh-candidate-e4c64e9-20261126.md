# T122 independent review handoff — candidate `e4c64e9`

## Candidate identity

- Commit: `e4c64e947bc9d06740c30068d764570d536a2a39`
- Tree: `a8acf6c59230d2a6e69de89d35aaba65d08acabc`
- Previous reviewed candidate: `35ce3b6b156bb33be842a360be3e918d6972eda3` / tree `7da64e73fc857541414ff440e78f779ca88a2790`
- Candidate worktree: `D:\temp\chimali-sec065-5148c8`; clean at capture.
- Review status: **Pending**. Previous review dispositions remain bound to their stated candidate until explicitly carried forward.

## Prior independent review

Candidate 35ce received 2 Accept, 52 Accept with limitation, 0 Needs correction, and 0 Unable to conclude across the 56-row diagnostic emitter register. Its recorded review is `t122-independent-review-refresh-candidate-35ce3b-20261126.md`.

## Change scope from candidate 35ce

The `35ce..e4c64e9` diff contains 29 paths (307 insertions, 550 deletions). In the 56-row diagnostic register, two rows require renewed attention:

- **Row 8 — `BaselineMeasurements` direct sink:** both direct `Log.println` sites are now guarded by the shared `isDebug` value. The non-debug path has explicit empty-output assertions. The implementation and focused test are the only changed T122 emitter files.
- **Row 56 — legacy Bluetooth HID authenticator:** the obsolete `:core:bluetooth` production module is removed from project settings and app dependencies, along with the API, implementation, Koin module, constants, module build file, README, and old implementation test. The production app binding and test binding are removed. Source search in the candidate finds no remaining references to the deleted class, module, or `:core:bluetooth` project. The active `:feature:fido2` HID implementation is retained.

The other 54 dispositions from candidate 35ce are unchanged in the exact diff and can be carried forward if the reviewer confirms their applicability to e4c64e9. Review the diff directly before recording that decision.

## Candidate evidence for changed rows

**Row 8 source:** `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt` — SHA-256 `9f56c17a105a837799f559909b90248981d87cc47a625a923343b1dd0f081f840`.

**Row 8 focused test:** `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/BaselineMeasurementsPrivacyTest.kt` — SHA-256 `408c965f22e542294c0e345792217e6c1f4d17e4d39193d7558ff65bdb6979e6`.

The exact e4c64e9 coverage capture includes the focused test: 2/2 passed. Its JUnit XML SHA-256 is `8445a0e83892365fa3ea3faf97225db0eed0da13a1bce20f4c013e0620a3510e`. The app wiring instrumentation suite passed 3/3 on the API 35 AOSP emulator; the exact capture records the suite. Source removal and the wiring pass do not establish live HID or production signing behavior.

The local candidate capture also ran 1,892/1,892 required tests successfully. Its module/repository floors passed; overall comparison failed because the exact target capture could not proceed. Capture identity, verifier decision, invocation parameters and artifact hashes are recorded in `t123-coverage-candidate-e4c64e9-20261126.md`.

## Requested independent disposition

Please review the exact candidate `e4c64e947bc9d06740c30068d764570d536a2a39` and tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`, not a prior freeze. Record:

1. Whether the 54 unchanged candidate-35ce dispositions carry forward unchanged.
2. A disposition for **row 8**, assessing whether `isDebug` adequately limits the direct sink and whether the assertions support that conclusion.
3. A disposition for **row 56**, assessing removal of the obsolete module from production scope, including the deleted `:core:bluetooth` project and remaining limitations.
4. Reviewer name/role/date, evidence inspected, rationale, and any limitations.

Use Accept, Accept with limitation, Needs correction, or Unable to conclude for each changed row and the carry-forward decision. This is semantic diagnostic review, not release acceptance.

## Open T122 gates

- Row 54 API 29 composite deletion stall remains unexplained; the observed retries and enhanced probe did not establish its cause.
- Live Android HID host interaction has not been demonstrated for the active `:feature:fido2` implementation.
- Production signing and production runtime-destination behavior remain unverified.
- Remaining configured emitter, failure-path, and destination coverage is incomplete.
- The accepted-target regression comparison is unavailable, and hosted integration remains waived/unverified.

T122 remains open regardless of the dispositions for rows 8 and 56 until its remaining gates are resolved or explicitly dispositioned in candidate-bound evidence.

---

## Reviewer response

**Reviewer:** Independent security reviewer (Antigravity agent, session `82c37858`)  
**Role:** Independent semantic reviewer — not implementer, not policy acceptor, not production signing authority  
**Date:** 2026-11-26  
**Candidate reviewed:** `e4c64e947bc9d06740c30068d764570d536a2a39` / tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`  
**Prior candidate reviewed:** `35ce3b6b156bb33be842a360be3e918d6972eda3` / tree `7da64e73fc857541414ff440e78f779ca88a2790`

---

### Evidence inspected

1. **This handoff document** (`t122-independent-review-refresh-candidate-e4c64e9-20261126.md`) — full 53-line read.
2. **Candidate commit & tree verification** (`git show -s --format="%H %T" e4c64e947bc9d06740c30068d764570d536a2a39`) — confirmed `e4c64e947bc9d06740c30068d764570d536a2a39` / `a8acf6c59230d2a6e69de89d35aaba65d08acabc`.
3. **Exact diff `35ce3b6b..e4c64e94 --stat`** — confirmed 29 changed paths (307 insertions, 550 deletions).
4. **Source & test diffs (`git diff 35ce3b6b e4c64e94`)** for:
   - `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt`
   - `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/BaselineMeasurementsPrivacyTest.kt`
   - `app/build.gradle.kts`, `settings.gradle.kts`, `app/src/main/kotlin/com/chimali/ChimaliApplication.kt`, `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt`
5. **Candidate source & test reads (`git show e4c64e94:...`)** for `BaselineMeasurements.kt`, `BaselineMeasurementsPrivacyTest.kt`, `core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt`, and `TEST-BaselineMeasurementsPrivacyTest.xml`.
6. **Cross-repo reference check (`git grep` on `e4c64e94`)** across `app/`, `core/`, `feature/`, and `settings.gradle.kts` for `core:bluetooth`, `core.bluetooth`, `BluetoothHidAuthenticator`, `BluetoothHidConstants`, and `bluetoothModule` — zero matches.
7. **Coverage assessment report** (`t123-coverage-candidate-e4c64e9-20261126.md`) — full 67-line read.

---

### 1. Carry-forward of the 54 unchanged dispositions — **Accept with limitation**

The `35ce3b6b..e4c64e94` diff touches 29 paths:
- `:core:bluetooth` module deletion and app/test wiring removal (Row 56).
- `BaselineMeasurements.kt` and `BaselineMeasurementsPrivacyTest.kt` (Row 8).
- Coverage harness, policy/fixture files under `tools/coverage/`, `tools/hdk-coverage.init.gradle`, and `specs/065-security-secret-cleanup/` documentation/evidence.

No other production diagnostic-emitter file in the T122 56-row register was modified between `35ce3b6b` and `e4c64e94`. Accordingly, the 54 unchanged dispositions from candidate `35ce3b6b` (rows 1–7 and 9–55: 2 `Accept` [rows 4, 20] and 52 `Accept with limitation` [rows 1–3, 5–7, 9–19, 21–55]) **carry forward unchanged** to candidate `e4c64e94`, subject to all previously recorded limitations (including the Row 54 API 29 composite deletion stall, production-signing gap, and live HID peer gap).

---

### 2. Row 8 disposition (`BaselineMeasurements.kt`) — **Accept with limitation**

**Assessment of `isDebug` gate:**  
Both direct `Log.println(Log.INFO, TAG, ...)` call sites in `BaselineMeasurements.kt` — in `reportAccepted()` (line 132) and `disconnect()` (line 152) — are now guarded by `com.chimali.core.common.isDebug` (`if (isDebug)` and `if (isDebug && incomplete.isNotEmpty())`). `isDebug` delegates to `determineAndroidDebugFlag()`, which inspects `(app.applicationInfo.flags and ApplicationInfo.FLAG_DEBUGGABLE) != 0` via `ActivityThread.currentApplication()` and returns `false` on reflection failure. This suppresses direct `Log.println` emission in non-debuggable release builds without requiring a separate `CLS-FIDO-006` release-Logcat policy exception.

**Assessment of assertions:**  
`BaselineMeasurementsPrivacyTest.kt` mocks `Log.println` via `mockkStatic(Log::class)` for both `reportAccepted` and `disconnect`, asserting `records.isEmpty()` when `!isDebug`, and retains the reflection check confirming no public measurement entrypoint accepts `String` parameters. The retained JUnit XML (`2/2` passed) records `Error: Failed to determine build variant via reflection: ActivityThread class not found` in `<system-out>`, confirming `isDebug` evaluated to `false` on the JVM host and directly exercised the non-debug suppression branch.

**Accepted limitations:**
1. The host test mocks `Log.println` and relies on `ActivityThread` absence (`ClassNotFoundException` -> `false`) rather than running a release-built Android APK with `FLAG_DEBUGGABLE == 0`.
2. Only the `!isDebug` branch executed in the JVM host run; the `isDebug == true` branch was not exercised in that run, and `determineAndroidDebugFlag()` falls back to `System.getProperty("chimali.debug") == "true"` if `currentApplication()` returns `null`.
3. Production-signed runtime-destination behavior on device remains unverified.

---

### 3. Row 56 disposition (`BluetoothHidAuthenticatorImpl` / `:core:bluetooth`) — **Accept with limitation**

**Assessment of removal:**  
The obsolete `:core:bluetooth` module (`BluetoothHidAuthenticator.kt`, `BluetoothHidAuthenticatorImpl.kt`, `BluetoothModule.kt`, `BluetoothHidConstants.kt`, `build.gradle.kts`, `iosMain/README.md`, and `BluetoothHidAuthenticatorImplTest.kt`) is deleted from `e4c64e94`. `settings.gradle.kts`, `app/build.gradle.kts`, `ChimaliApplication.kt`, and `VaultPasskeyWiringTest.kt` no longer include `:core:bluetooth` or `bluetoothModule`. A `git grep` across `app/`, `core/`, `feature/`, and `settings.gradle.kts` at `e4c64e94` confirms zero remaining references. Removing this obsolete module eliminates the row 56 diagnostic emitter, its startup `Logger.e` on raw tag `"BluetoothHID"`, and the double `BluetoothHidDevice` proxy acquisition at app start, while retaining the active `:feature:fido2` HID implementation (`BluetoothHidDeviceWrapper` / `BluetoothHidTransportImpl`).

**Accepted limitations:**
1. App wiring (`VaultPasskeyWiringTest`, 3/3 passed per handoff) was exercised on an API 35 AOSP emulator, not via a production-signed release R8 build.
2. Live Android HID host interaction and production runtime behavior for the retained `:feature:fido2` HID implementation remain undemonstrated.

---

### Overall T122 status for candidate `e4c64e94`

- **56-row register summary:** 2 `Accept` (rows 4, 20), 54 `Accept with limitation` (including rows 8 and 56, with row 56 resolved by deletion from production scope), 0 `Needs correction`, 0 `Unable to conclude`.
- **T122 remains open.** Per the handoff, the following candidate-level gates remain unresolved:
  1. Row 54 API 29 composite deletion stall (`CredentialManagementViewModel`) remains unexplained.
  2. Live Android HID host interaction is undemonstrated for the active `:feature:fido2` implementation.
  3. Production signing and production runtime-destination behavior remain unverified.
  4. Remaining configured emitter, failure-path, and destination coverage is incomplete.
  5. Accepted-target regression comparison is unavailable (`6ca153ca` still contains `:core:bluetooth`, which the candidate coverage policy no longer maps), and hosted integration remains waived/unverified.

## Implementer evidence-scope reconciliation after review

The exact e4c64e9 coverage bundle contains the candidate-bound `BaselineMeasurementsPrivacyTest` XML (SHA-256 `8445a0e83892365fa3ea3faf97225db0eed0da13a1bce20f4c013e0620a3510e`): 2/2 passed, with an empty `<system-out>`. The `ActivityThread class not found` line cited in the row 8 review is in the supplemental pre-refresh XML (SHA-256 `52bb7c654b5700c0f3d8f810c33a560235115729a935c3fba365d8d473c31443`), whose recorded `BaselineMeasurements.kt` source hash is `52e6f2dd684a56dbb1742c069cc53ac06cd11d1b0f5cbe7ef9bd49a33648eeea`; the e4c64e9 source hash is `9f56c17a105a837799f559909b90248981d87cc47a625a923343b1dd0f081f840`. The test source hash is identical (`408c965f22e542294c0e345792217e6c1f4d17e4d39193d7558ff65bdb6979e6`), and the pre-refresh report describes the production-source difference as an import-order-only correction. Accordingly, the `!isDebug` runtime observation is supplemental pre-refresh evidence; the exact e4c64e9 XML itself records the pass but does not independently record which conditional branch ran. The row 8 disposition remains Accept with limitation, and the branch-observation scope should be read with this qualification.
