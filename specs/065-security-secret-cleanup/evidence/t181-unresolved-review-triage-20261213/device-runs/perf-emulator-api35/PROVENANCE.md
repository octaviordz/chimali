# Perfetto/atrace device runs — c90dcff6, API 35 emulator

Date: 2026-12-13. Candidate: commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`, tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.

## Device

- AVD `sec065_candidate3b_aosp35`, Android 15 (API 35), x86_64 userdebug image `sdk_slim_x86_64` (see `device-fingerprint.txt`).
- `adb root` available (userdebug). Perfetto v46.0 present at `/system/bin/perfetto`.

## Tracing precondition

The five `com.chimali.fido2.util.performance.*DeviceTest` classes gate on `Trace.isEnabled()`
("Start Perfetto with this test app in atrace_apps"). A Perfetto session was started before the
runs with `perfetto-atrace.cfg` (linux.ftrace `atrace_categories: "view"`,
`atrace_apps: "com.chimali.fido2"`, `atrace_apps: "com.chimali.fido2.test"`, 900 s duration).
This satisfies the precondition; without it all five cases skip (or, for
`LowerOverheadControlExplorationDeviceTest`, fail with `IllegalStateException` because it uses
`check()` instead of `assumeTrue()` — a harness inconsistency, not a product defect).

## Test APK and runs

- APK: `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`
  (self-instrumenting, package `com.chimali.fido2.test`, runner `androidx.test.runner.AndroidJUnitRunner`),
  built at c90dcff6 by `:feature:fido2:connectedAndroidDeviceTest` task graph (compile tasks
  executed 2026-12-13; see Gradle output in session).
  - APK SHA-256: `119250db0de2f46cf1a3f24d60e3b4b5d5cfbe3908e5431d66153023d4c7dde4`
    (aapt2 badging: minSdk 28, targetSdk 37, compileSdk 37, versionCode/versionName empty).
  - Installed identity: `com.chimali.fido2.test` via `adb install -r`; instrumentation
    targetPackage = `com.chimali.fido2.test` (self-instrumenting). Uninstalled after runs.
- Uncommitted inputs at run time: the c90 worktree carried uncommitted T181 evidence files
  and one uncommitted test-only source (`core/domain/src/commonTest/.../VaultCommandOwnershipTest.kt`);
  the fido2 androidDeviceTest APK contains only androidDeviceTest sources, so tested
  production code is c90-identical. No production source was modified for these runs.
- `adb install -r` then five `am instrument -w` runs, one per class, with the protocol arguments
  each test requires (frozen candidates, run IDs, conditions). Full raw transcripts:
  `instrument-PerformanceTraceDeviceTest.txt`, `instrument-EmpiricalCalibrationDeviceTest.txt`,
  `instrument-FilteredMeasurementPilotDeviceTest.txt`,
  `instrument-LowerOverheadControlExplorationDeviceTest.txt`,
  `instrument-TraceOverheadExplorationDeviceTest.txt` — all report `OK (1 test)`.
- Arguments used:
  - `EmpiricalCalibrationDeviceTest`: `calibration_phase=holdout`, `candidate_c_ns=530677`,
    `candidate_h_ns=19442969` (frozen values in test source), `calibration_condition=quiet`,
    `run_id=f062-asus35-calibration-01-quiet-001`
  - `FilteredMeasurementPilotDeviceTest`: `run_id=f062-measure-pilot-01-quiet-001`, `condition=quiet`
  - `LowerOverheadControlExplorationDeviceTest`: `run_id=f062-overhead-explore-07-quiet`,
    `condition=quiet`, `order_seed=1`
  - `TraceOverheadExplorationDeviceTest`: `run_id=f062-overhead-explore-01-quiet`, `condition=quiet`
  - `PerformanceTraceDeviceTest`: none
- `perfetto-atrace.cfg` is the exact trace config; `atrace-session.pftrace`
  (4,366,574 bytes) is the flushed Perfetto trace covering the `am instrument`
  runs, pulled after the 900 s session completed.
- Measurement CSVs were pulled from `/data/data/com.chimali.fido2.test/files/` (app was kept
  installed for the manual runs; `adb uninstall com.chimali.fido2.test` afterward — Success).
- Each test ran twice: once via Gradle `connectedAndroidDeviceTest` (XML in
  `feature/fido2/build/outputs/androidTest-results/`) and once via `am instrument` for transcript
  capture; the CSVs in this directory are from the `am instrument` runs.

## Scope limits

- Emulator/x86_64 API 35 only — does not establish physical-device, BLE/HID peer, or
  production-variant behavior. Quiet condition only (no `cpu_load` runs).
- CSVs are synthetic measurement artifacts; pass/fail evidence is the instrument transcript.
