# T181 reassessment request R3 — 16 rows with c90 API 35 emulator device evidence

**Candidate:** commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`, tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.
**Scope:** exactly the 16 `review_item_id`s below. These rows were previously
`open_run_recorded_preconditions_unmet`; new c90-bound device evidence is supplied here.
The R2 packet (`reviewer-instructions-r2.md`, 20 rows) is a separate pending request and is
not modified by this one.

## Device and method

- Emulator AVD `sec065_candidate3b_aosp35`, Android 15 / API 35, x86_64 userdebug
  (`sdk_slim_x86_64`; fingerprint in each evidence dir's `device-fingerprint.txt`).
- Test APK `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`
  (self-instrumenting `com.chimali.fido2.test`), built at c90 by the
  `:feature:fido2:connectedAndroidDeviceTest` task graph on 2026-12-13.
- Perfetto tracing precondition: the five `util.performance` device tests require
  `Trace.isEnabled()`; satisfied by a `perfetto --txt` session with
  `atrace_apps: com.chimali.fido2` + `com.chimali.fido2.test`
  (`perf-emulator-api35/perfetto-atrace.cfg`, 900 s). Without it the cases skip —
  or `LowerOverheadControlExplorationDeviceTest` fails via `check()` instead of
  `assumeTrue()` (harness inconsistency; not a product defect).
- Parameterized tests were run via `adb shell am instrument -w` with the frozen
  protocol arguments recorded in `perf-emulator-api35/PROVENANCE.md`; raw transcripts
  (`instrument-*.txt`) and pulled measurement CSVs are in that directory.

## Group A — Perfetto/atrace performance tests (8 rows)

Evidence: `device-runs/perf-emulator-api35/` (PROVENANCE.md, perfetto-atrace.cfg,
device-fingerprint.txt, 5 instrument transcripts, 4 measurement CSVs).

- `U-FIDO-LOOKUP-TRACE-DEVICE-TEST-001` — `PerformanceTraceDeviceTest` OK(1 test)
- `U-FIDO-PERF-CALIBRATION-DEVICE-TEST-001` — `EmpiricalCalibrationDeviceTest` OK(1 test),
  holdout phase, frozen C=530677/H=19442969, quiet condition
- `U-FIDO-PERF-FILTERED-PILOT-DEVICE-TEST-001` — `FilteredMeasurementPilotDeviceTest` OK(1 test)
- `U-FIDO-PERF-OVERHEAD-CONTROL-DEVICE-TEST-001` — `LowerOverheadControlExplorationDeviceTest` OK(1 test)
- `U-FIDO-PERF-TRACE-OVERHEAD-DEVICE-TEST-001` — `TraceOverheadExplorationDeviceTest` OK(1 test)
- `U-FIDO-LOOKUP-TRACE-CONTEXT-001`, `U-FIDO-LOOKUP-TRACE-SECTION-001`,
  `U-FIDO-LOOKUP-TRACE-SINK-001` — the classes under test
  (`Fido2OperationTraceContext`, `PerformanceTrace`, `AndroidLookupTraceEventSink`)
  are exercised directly by all five passing runs above.

## Group B — BLE classes on emulator (1 row)

Evidence: `device-runs/ble-emulator-api35/` (TEST-ble-classes-c90-api35.xml,
device-fingerprint.txt).

- `U-FIDO-BT-TRANSPORT-PAIRED-EVENT-001` — `BluetoothHidTransportDisconnectDeviceTest
  .hidDisconnectCancelsPendingAuthenticationAndErasesTheProductionWalletOwner` PASSED.
  Suite context: 11 BLE-class cases, 8 pass, 3 fail on emulator BLE hardware absence
  ("Bluetooth LE scanner is unavailable", "did not provide a Bluetooth GATT server",
  advertiser NPE) — recorded as environment preconditions, not product defects.
  `FidoBleLifecycleDeviceTest` 4/4 and `FidoBleSecurityDeviceTest` 3/4 also passed.

## Group C — remaining device suite (7 rows)

Evidence: `device-runs/suite-emulator-api35/` (TEST-remaining-classes-c90-api35.xml,
device-fingerprint.txt): 17 classes, **55/55 tests PASSED, 0 failures** — crypto
(15), settings repository (6), user-verification (2), performance assessment (10),
UI lifecycle/components (20), auth-notification privacy (2).

- `U-FIDO-UV-SERVICE-CONTRACT-001`, `U-FIDO-UV-SERVICE-CACHE-001`,
  `U-FIDO-UV-TYPES-OWNER-001` — `UserVerificationServiceDeviceTest` 2/2 PASSED
  (direct coverage of the service contract/impl/types under review)
- `U-FIDO-RESET-PERF-FIXTURE-001`, `U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001` —
  `SimulatedAssessmentFixture` (androidSharedTest) is exercised by
  `AndroidSimulatedLatencyAssessmentTest`/`AndroidTimingAssessmentTest`/
  `AndroidMeasurementReportTest`, all PASSED
- `U-SEC065-FIDO-013-LIFECYCLE-HELPER` — `LifecycleClearedStateTest` PASSED
- `U-SEC065-FIDO-024-EDIT-SCREEN` — `EditPairedDeviceScreenLifecycleTest` PASSED

## Row-specific crosswalk

`r3-row-crosswalk.csv` binds each of the 16 rows to the exact test method,
assertion/output, result artifact, reviewed source path, test-source identity,
runtime environment, supported claim, heap applicability, and what remains
unverified. Group-suite success is not used to infer that every related owner
path was exercised; only the named methods/assertions are claimed.

## Preservation notes (per reviewer request)

- The five Group A passes are **emulator, quiet-condition observations only**.
  The earlier API 29 `LowerOverheadControlExplorationDeviceTest` failure remains
  visible in `device-runs/TEST-Mi-A2-10-fido2-device-tests-c90-20261213.xml` and
  `device-runs/README.md` §1; the precondition-handling inconsistency
  (`check()` vs `assumeTrue()`) is recorded separately as a harness issue.
- All three BLE failures and their error messages are retained verbatim in
  `ble-emulator-api35/TEST-ble-classes-c90-api35.xml`; the emulator's missing
  scanner/GATT-server capabilities are documented as the observed environment
  limitation — the failed cases are neither passes nor confirmed product defects.
- The emulator `BluetoothHidTransportDisconnectDeviceTest` pass does **not**
  establish physical BLE/HID peer interoperability; that gate stays open.
- The 55 Group C passes are scoped to the methods/assertions actually executed;
  provider, OS/IME, production-variant (release/R8), physical-device, and heap
  limitations apply where relevant (see crosswalk `remains_unverified` column).

## Explicitly out of scope / remain open

- BLE physical-corpus and reconnect-stress rows stay open: gated behind
  `runFidoBlePhysicalCorpusClient`/`runFidoBleReconnectStress` instrumentation flags
  and require a physical BLE peer.
- BLE discovery/advertiser/GATT-server rows stay open: emulator lacks LE scanner and
  GATT server (3 recorded failures are environment preconditions).
- The remaining `row_specific_runtime_path_unproven` rows keep their limitation:
  group-suite success does not prove each row-specific runtime path; reviewer
  disposition requested per row.
- iOS (2), physical BLE/HID peer, provider/OS/IME external gates unchanged.

For each of the 16 rows: row-specific disposition, assertion-adequacy,
runtime/heap applicability, limitations, rationale. Distinguish missing evidence
from failed behavior.
