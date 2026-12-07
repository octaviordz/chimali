# T168 Candidate-Bound Clipboard Process-Termination Evidence — b8859f87

Date: 2026-12-01 (device runs completed during this session)

## Identity and scope

- Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
- Candidate tree: `21a4afea277fba8833bb51625c66d135eed7beea`
- Build variant: `clipboardAudit` (debuggable, unminified, debug-signed). It uses the production `AndroidClipboardManagerService` through the isolated clipboard audit graph.
- Scenario: copy a synthetic sensitive marker, ordinarily terminate the target process with `am kill`, wait 31 seconds after the deadline, then observe clipboard metadata from the separate observer process. The observer uses its private ownership token and does not export clipboard text.
- Target APK SHA-256: `9034061628157455735BBCBF108BB0EFFAA9D17DFF4FFD0F5F79B12CD64600DB`.
- Observer/test APK SHA-256: `9bbd703ad6f4ebddc134e42c82b106d3daee715caabe407df2f43f374cc71890`.
- Candidate-bound source SHA-256 values:
  - `core/common/src/androidMain/kotlin/com/chimali/core/clipboard/AndroidClipboardManagerService.kt`: `2dd6dbc9085ceb4625a9587779dd329b1f3fa5e01ae389c8532fe8b97eb38f8d`
  - `core/common/src/commonMain/kotlin/com/chimali/core/clipboard/di/ClipboardModule.kt`: `6c73163c1b3a6b74ef5a3206da4f64d0e276e685174a5780cfef2c57f698f647`
  - `app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt`: `069d80cabe960d3d7c5db795bfd74e4138291169eb0231899c562ddb25d0ee66`
  - `app/src/androidTest/java/com/chimali/security/ClipboardObserverActivity.java`: `acd092ba8fb10c85044f437af9315ee51908e06f0b82c687f27f67b2ac4af699`
  - `app/src/androidTest/kotlin/com/chimali/security/ClipboardObserverIsolationTest.kt`: `28ee68d4e452171803b50b4a68357279c2f1a9a13409514bb43e652763a877f2`
  - `tools/security/run-clipboard-observation.ps1`: `b2efd4b0c0ac0360abfa892a851c6bb5d5604544439903a960e3205d7c489a4c`
  - `tools/security/clipboard-observation-classification.ps1`: `c9daf647f28aa64781e24ccf430f4445297f8f84591b416b16a153cb1b63713b`

## Results

| Device | Run ID | Wait after termination | Observer classification | Sensitive flag | Observer cleanup | Controller status | JSON SHA-256 |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| Xiaomi Mi A2, API 29 (`2ac6876`) | `t168b8859api29term20261202` | 31,006 ms | `marker-match` | true | `verified-absent-after-clear-request` | `Unverified (ordinary process termination; no terminal cleanup outcome observed)` | `3abde19591f8dd144abcc8b42e0432ba0471e9d9f64c3adaf7bac69b1fb8ff22` |
| Android ATD emulator, API 35 (`emulator-5554`) | `t168b8859api35term20261202` | 31,010 ms | `marker-match` | true | `verified-absent-after-clear-request` | `Unverified (ordinary process termination; no terminal cleanup outcome observed)` | `67e83d6cd522a99da42b9ac35362f6fe7923c1ca12b1de0477d8e932b2072db5` |

## Interpretation and limits

On both devices the observer still identified Chimali's synthetic sensitive clip after the 30-second deadline and the target process had been killed. The target emitted no terminal cleanup outcome. The observer then performed an ownership-checked clear and verified absence. These runs do not show automatic cleanup after process termination; the observer cleanup is not attributed to the app.

The controller's result remains `Unverified`; this is not a pass for the 30-second cleanup behavior. The runs cover one ordinary `am kill` scenario per device, one debug/test-only variant, and synthetic data. They do not cover force-stop, locked/sleep behavior, OEM-specific process management, production signing/R8, or other clipboard destinations. No production user data was examined. Target and observer test packages were uninstalled from both devices after the runs.

This is an implementation-author evidence supplement created after the independent review. It does not alter the reviewer's 347-row response or disposition. The reviewer must reassess affected rows before any change to their dispositions. Candidate tree remains unchanged; T168 stays open.

## Procedure

From a clean detached checkout of the exact candidate:

1. `:app:assembleClipboardAudit`
2. `-PchimaliClipboardAudit=true :app:assembleClipboardAuditAndroidTest`
3. Install only `com.chimali.clipboardaudit` and `com.chimali.clipboardaudit.test` on the listed test device.
4. Run `tools/security/run-clipboard-observation.ps1` with `Case=process-termination`, `PostTerminationWaitSeconds=31`, the explicit device serial, and the recorded run ID.
5. Verify the observer result, then uninstall both audit packages.

Raw JSON artifacts are the two `clipboard-observation-*.json` files in this directory. They contain sanitized classifications and timing metadata only.
