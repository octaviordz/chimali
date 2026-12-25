# T181 device/host run evidence — 2026-12-13

All runs executed in the c90 worktree
(`D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6`, detached
`c90dcff66996510ae0f74a2b2fbf94654fe0fc55`) on the physical Xiaomi Mi A2
(Android 10 / API 29, serial `2ac6876`) or host JVM. **Caveat:** the
worktree contained uncommitted evidence files plus one new test source
(`VaultCommandOwnershipTest.kt`, commonTest — test-only, no production
change) at run time; the fido2 device-test APK contains only
androidDeviceTest/androidTest sources, so tested production code is
c90-identical. New test-source provenance is recorded per run.

## 1. fido2 androidDeviceTest — six reviewer-flagged classes (Mi A2, API 29)

Command:
```
ANDROID_SERIAL=2ac6876 ./gradlew.bat :feature:fido2:connectedAndroidDeviceTest \
  "-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.util.performance.EmpiricalCalibrationDeviceTest,com.chimali.fido2.util.performance.FilteredMeasurementPilotDeviceTest,com.chimali.fido2.util.performance.LowerOverheadControlExplorationDeviceTest,com.chimali.fido2.util.performance.PerformanceTraceDeviceTest,com.chimali.fido2.util.performance.TraceOverheadExplorationDeviceTest,com.chimali.fido2.data.transport.FidoBleReconnectStressDeviceTest" \
  --no-configuration-cache --console=plain
```
Result: **BUILD FAILED — 7 cases, 1 failure, 6 skipped, 0 errors**
(`TEST-Mi-A2-10-fido2-device-tests-c90-20261213.xml`, SHA-256
`1c7279151944a3f45499a6b9f8eeea0bba779e2f18c1314f9f8a263e6627c721`).

- `EmpiricalCalibrationDeviceTest`, `FilteredMeasurementPilotDeviceTest`,
  `PerformanceTraceDeviceTest`, `TraceOverheadExplorationDeviceTest`:
  **skipped** — `AssumptionViolatedException`: Perfetto must be started
  with `com.chimali.fido2.test` in `atrace_apps` (device setup not
  performed; measurement/exploration tests, not correctness assertions).
- `FidoBleReconnectStressDeviceTest` (2 cases): **skipped** — requires
  `runFidoBlePhysicalCorpusServer`/`runFidoBleReconnectStress` flags and a
  separate physical FIDO BLE advertiser endpoint (ASUS test phone);
  unavailable — consistent with the recorded physical-peer external gate.
- `LowerOverheadControlExplorationDeviceTest::collectMatchedControls`:
  **FAILED** — `IllegalStateException: Android Q and enabled tracing
  required` thrown instead of an assumption skip. This is a test-harness
  defect candidate (precondition enforced via exception, not
  `Assume`), not evidence of a product defect. Recorded as a failed
  observation; not remediated in this pass.

Rows affected: the 9 `requires_row_specific_devicetest_run` /
`row_specific_runtime_path_unproven` FIDO performance/trace rows retain
their Unresolved status — the c90-bound run exists now but produced no
passing row-specific assertions (skips + 1 harness failure). The
physical BLE peer remains an external gate.

## 2. core:domain host test — new VaultCommand ownership assertions

Command:
```
./gradlew.bat :core:domain:testAndroidHostTest --tests "*VaultCommandOwnershipTest*" --console=plain
```
Result: **BUILD SUCCESSFUL — 3/3 pass, 0 failures/errors/skips**
(`host-runs/TEST-com.chimali.core.domain.eventsourcing.vault.VaultCommandOwnershipTest.xml`).
New test source `core/domain/src/commonTest/.../VaultCommandOwnershipTest.kt`
(direct `VaultCommand.clearSensitiveMemory()` assertions for
Create/Update/Delete, null-tolerant Update, Delete no-op). Directly
addresses the `U-VAULT-COMMAND-OWNER-001` reviewer gap ("direct
VaultCommand unit assertions not separately enumerated"). Bound to
working tree = c90 + this test-only addition; awaits reviewer
reassessment.

## 3. core:security host tests — HDK manager API coverage (c90)

Command:
```
./gradlew.bat :core:security:testAndroidHostTest \
  --tests "*HdkP256Test*" --tests "*HdkTypesOwnershipTest*" \
  --tests "*SecurityApiOwnershipContractTest*" --tests "*MasterSeedGeneratorContractTest*" \
  --console=plain
```
Result: **BUILD SUCCESSFUL** — `HdkP256Test` 6/6, `HdkTypesOwnershipTest`
2/2, `SecurityApiOwnershipContractTest` 3/3, 0 failures/errors/skips
(`host-runs/TEST-com.chimali.core.security.*.xml`). `HdkP256Test`
exercises `HdkManager.deriveChild`/`deriveChildPrivateKey` directly:
frozen independent vectors, parent/child scalar-point correspondence,
owned-factor composition, and rejection of malformed
secrets/scalars/points/mismatched pairs — API-level behavioral evidence
for `U-SEC-HDK-MANAGER-API-001` beyond type-ownership tests.
`MasterSeedGeneratorContractTest` produced no XML under this filter
(name/source-set mismatch); recorded, not claimed.

## Not run (recorded as open prerequisites)

- `:feature:fido2` Perfetto-enabled rerun (requires `perfetto -a
  com.chimali.fido2.test` device setup).
- diagnosticDebug/diagnosticRelease, clipboardAudit(+minified) variant
  builds/runs.
- app-level device checks for `U-APP-NAV-PREFERENCES-001`,
  `U-APP-ROUTING-PROJECTION-001`, `U-VAULT-PASSWORD-DETAIL-COPY-001`,
  `U-VAULT-SAVE-ERROR-TEXT-001`.
- `:macrobenchmark:connectedBenchmarkAndroidTest` c90 run.

## 4. API 35 emulator runs — Perfetto/atrace, BLE classes, remaining suite (2026-12-13, later same day)

Device: emulator AVD `sec065_candidate3b_aosp35`, Android 15 / API 35,
x86_64 userdebug (`sdk_slim_x86_64`), `adb root` available. Perfetto v46.

### 4a. Perfetto-gated performance tests — all 5 PASS

The Mi A2 skips were a missing device precondition, not a product gap:
the tests require `Trace.isEnabled()` (Perfetto `atrace_apps` must name
`com.chimali.fido2.test`). A `perfetto --txt` session was started with
`perf-emulator-api35/perfetto-atrace.cfg` (`atrace_categories: "view"`,
`atrace_apps` for both packages, 900 s). The self-instrumenting test APK
was installed manually and each class run via `am instrument -w` with the
frozen protocol arguments recorded in `perf-emulator-api35/PROVENANCE.md`.

Result: **all 5 classes OK (1 test) each** — raw transcripts
`perf-emulator-api35/instrument-*.txt`, measurement CSVs pulled from the
test app's filesDir. This also resolves the earlier
`LowerOverheadControlExplorationDeviceTest` "failure": with tracing
enabled and valid args it passes; the Mi A2 failure was the same
`check()`-instead-of-`assumeTrue()` harness inconsistency.

### 4b. BLE transport/lifecycle classes — 8/11 pass, 3 environment failures

`ble-emulator-api35/TEST-ble-classes-c90-api35.xml`: 11 cases across
`FidoBleAdvertiserDiscoveryDeviceTest`, `FidoBleSecurityDeviceTest`,
`NordicBleLegacyAdvertisingDeviceTest`, `BluetoothHidTransportDisconnectDeviceTest`,
`FidoBleLifecycleDeviceTest`. 8 pass (incl. HID disconnect wallet-owner
erase and all 4 BLE lifecycle cases); 3 fail on emulator BLE hardware
absence (no LE scanner / no GATT server / advertiser NPE) — environment
preconditions, not product defects. BLE corpus/reconnect-stress classes
remain gated behind explicit instrumentation flags + physical peer.

### 4c. Remaining device suite — 55/55 PASS

`suite-emulator-api35/TEST-remaining-classes-c90-api35.xml`: 17 classes,
55 tests, 0 failures — crypto persistence/lifecycle (15), settings
repository (6), user-verification service (2), performance assessment
(10), UI lifecycle/components (20), auth-notification privacy (2).

Test APK uninstalled after runs; pre-existing packages untouched.
