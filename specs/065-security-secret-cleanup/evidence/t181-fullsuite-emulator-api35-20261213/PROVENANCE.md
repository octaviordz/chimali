# Provenance — full fido2 device-test suite, API 35 emulator (c90dcff6)

## Candidate binding

- Repository: `D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6` (detached HEAD)
- Commit: `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`
- Tree: `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`
- Working tree at run time: uncommitted test-only additions (`VaultCommandOwnershipTest.kt`) and evidence files only; no production source modified. Reviewed/test sources are the committed files at the commit above.

## Test artifact

- APK: `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`
- APK SHA-256: `119250db0de2f46cf1a3f24d60e3b4b5d5cfbe3908e5431d66153023d4c7dde4`
- aapt2: minSdk 28, targetSdk 37; test namespace `com.chimali.fido2.test` (self-instrumenting)
- Built by `:feature:fido2:assembleAndroidDeviceTest` (KMP `androidDeviceTest` source set, which includes `src/androidDeviceTest/kotlin` and `src/androidTest/kotlin` per `feature/fido2/build.gradle.kts` line ~186)

## Device

- Emulator `emulator-5554`, AVD `sec065_candidate3b_aosp35`, API 35 x86_64 (`sdk_slim`, userdebug — adb root available)
- Fingerprint: see `device-fingerprint.txt` (same device identity as `device-runs/*-emulator-api35/`)

## Run

- Task: `:feature:fido2:connectedAndroidDeviceTest` (unfiltered — all 35 suites, 99 tests)
- Result XML timestamp: `2026-12-13T20:56:29` (UTC) — this is the **first** full-suite run, executed **before** Perfetto `atrace_apps` tracing was enabled
- Result: **99 tests — 88 passed, 4 failed, 7 skipped**
- Failures (all environment/precondition, not asserted product defects):
  - `FidoBleAdvertiserDiscoveryDeviceTest.activeAuthenticatorAdvertisesTheFidoServiceUuid` — "Bluetooth LE scanner is unavailable"
  - `FidoBleSecurityDeviceTest.androidGattHostRegistersBothServicesBeforeReportingReady` — "Android did not provide a Bluetooth GATT server"
  - `NordicBleLegacyAdvertisingDeviceTest.connectableLegacyAdvertisingStartsOnApi28Plus` — emulator BT stack dead (`svc bluetooth enable` reports Success, state stays OFF)
  - `LowerOverheadControlExplorationDeviceTest.collectMatchedControls` — `check()`-vs-`assumeTrue()` harness inconsistency when tracing precondition unmet and required `-e` args absent (passed later with args + tracing; see `device-runs/perf-emulator-api35/`)
- Skips (7): 2 physical-peer BLE corpus/reconnect cases (`assumeTrue` physical peer absent) + 5 `util.performance` cases (tracing precondition unmet — all later passed with Perfetto atrace active; see `device-runs/perf-emulator-api35/`)

## Relationship to sealed packets

This XML was produced by the same unfiltered `connectedAndroidDeviceTest` invocation whose filtered subsets were preserved in the sealed triage directory (`ble-emulator-api35/`, `suite-emulator-api35/`, `perf-emulator-api35/`). The full XML additionally contains the **presentation/UI/migration suites** (see README.md) that were not itemized in the R3 packet. It is preserved here as supplemental evidence under the new-revision policy; the sealed R2/R3 manifests and tracking CSV are unchanged.
