# Candidate 3b configured diagnostic output probe — 2026-11-22

## Candidate and build

- Frozen source candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`, checked out clean and detached.
- Variant: `diagnosticRelease`, an isolated release-derived package (`com.chimali.diagnosticrelease`), built from the frozen candidate worktree.
- App APK SHA-256: `1e0f00e51089c2fe01b8684115abfc4505e8ebc7e33436b7757e960b43d9300f`.
- Instrumentation APK SHA-256: `0c1f97a033d323e0027737c079ee52eb940e98bff82e19bad186d4526bdc5886`.
- Toolchain: Gradle 9.6.0; Android Studio JBR 25.0.4; isolated API 35 AOSP ATD emulator. The APKs and test XMLs are retained in the candidate worktree build outputs; the device result XMLs are copied below.

## Procedure and observations

Ran `:app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --rerun-tasks -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest -Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_SYNTHETIC_MARKER_3B_RUN_001 -Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_CANDIDATE_3B_20261122 -Pandroid.testInstrumentationRunnerArguments.expectedDebug=false -PchimaliTestBuildType=diagnosticRelease`.

The connected-device task selected **all four ADB devices**, including three devices that were already attached, rather than just the newly created isolated AVD. The run therefore installed and executed the isolated `diagnosticRelease` test target on all four. It did not target or replace the normal `com.chimali` app package. Afterward, a package-list check found no `com.chimali.diagnosticrelease` package on any of the four devices; no app data was cleared and no log buffers were cleared after the run.

| Device | Observed result |
| --- | --- |
| New `sec065_candidate3b_aosp35` AVD, API 35 | 2/2 tests passed |
| Existing `dev35_aosp_atd_x86_64_Pixel_2` AVD, API 35 | 2/2 tests passed |
| Xiaomi Mi A2, API 29 | 2/2 tests passed |
| Moto G Stylus 5G (2022), API 33 | 1/2 passed; `configuredWritersRedactSyntheticValuesAndOmitThrowableDetails` failed the release Logcat assertion |

The passing cases show that synthetic message, structured tag and throwable values are redacted in the release-derived app-private log, and the rotation/fallback test passes on all four devices. The Moto failure is **inconclusive for app Logcat output**: the test filters every Logcat line containing its run ID, and the captured Moto Logcat contains an `adbd` line that prints the `am instrument` command and its synthetic marker/run-ID arguments. That instrumentation command-line record is sufficient to trigger the test's “Release FIDO diagnostics must not reach Logcat” assertion. It is not evidence that Chimali's FIDO writer emitted the marker. The exact synthetic-only line is retained in `moto-adbd-instrumentation-logcat-line.txt`; the test must distinguish app-emitted diagnostics from instrumentation transport before this device result can pass. Because all connected devices ran concurrently, the observations are not independent isolation evidence for the three previously attached devices.

After that connected-device run, the direct performance Logcat test was installed and executed **only** on `emulator-5580` using serial-scoped `adb -s emulator-5580` install and `am instrument` commands. `DirectFidoPerformanceLogcatPrivacyTest.directPerformanceLogcatSinkEmitsOnlyFixedOperationAndTimingFields` passed 1/1. Its own process-filtered assertions observed the fixed `MakeCredential` operation/timing fields and disconnect reason, with raw, Base64 and hex synthetic packet values absent. A short Logcat excerpt and terminal result are retained. Both isolated diagnostic packages were uninstalled afterward.

The same direct-sink test was then installed and invoked **only** on the Xiaomi Mi A2 API 29 using serial-scoped `adb -s 2ac6876` commands. It passed 1/1; the process-filtered Logcat excerpt shows the fixed operation/timing fields and disconnect reason, without raw, Base64 or hex packet markers. Both diagnostic packages were uninstalled after the run. No other device was targeted by these direct ADB invocations.

### Isolated Moto follow-up

The configured-writer case was rerun from the same exact candidate APKs with explicit serial-scoped ADB install/instrument/uninstall commands on the physical Moto G Stylus 5G (2022), Android 13/API 33 (`ZY22G3FJSX`); no connected Gradle task or other device was targeted. The one-method invocation again failed the broad `Release FIDO diagnostics must not reach Logcat` assertion. The test reaches that assertion only after the app-private INFO/WARN redaction and throwable-omission assertions pass, so those app-private assertions passed for this candidate APK/device run. A serial-scoped, FIDO-tag-only Logcat query returned zero Fido2-tag lines and no match for the synthetic run ID or marker. The prior retained Moto `adbd` instrumentation-command line demonstrates the false-positive mechanism; the isolated tag-filtered observation is useful app-emitter evidence, but the configured-writer assertion is not counted as passed and the Moto Logcat disposition remains Unverified. The sanitized command/result, APK digests and cleanup disposition are recorded in `candidate-3b-diagnostic-results/moto-api33-isolated-configured-logcat-probe.txt`.

The direct `BaselineMeasurements` Logcat sink test was also run on that Moto device using the same candidate APKs and explicit serial-only ADB commands. It passed 1/1: its process-filtered assertions found the fixed operation/timing output and disconnect reason, while raw, Base64 and hex synthetic packet variants were absent. The test clears its synthetic packet array in `finally`. The sanitized transcript is `candidate-3b-diagnostic-results/direct-sink-moto-api33-instrumentation.txt`.

The configured crash-writer rotation/fallback test was then invoked alone on the same Moto serial and candidate APKs. It passed 1/1, asserting redacted synthetic content in both the active and rotated app-private files, fixed stderr fallback output when the files directory is unavailable, and run-directory cleanup. Its sanitized transcript is `candidate-3b-diagnostic-results/configured-rotation-fallback-moto-api33-instrumentation.txt`.

The MainActivity startup-permission direct Logcat test was invoked alone on the Moto/API 33 serial and on the isolated API 35 AVD using the same exact candidate APKs. Both passed 1/1 using process-filtered captures that required the fixed warning and rejected a synthetic permission-name marker. Sanitized transcripts are `candidate-3b-diagnostic-results/startup-permission-direct-logcat-moto-api33-instrumentation.txt` and `candidate-3b-diagnostic-results/startup-permission-direct-logcat-api35-instrumentation.txt`.

### Moto configured-writer UID-scoped follow-up

The configured-writer method was repeated on the Moto/API 33 using the exact candidate APK pair and fresh synthetic values. Its broad JUnit Logcat assertion failed again after the app-private redaction and throwable-omission assertions passed. Android UID-scoped Logcat queries for both the app and instrumentation package found zero synthetic marker/run-ID hits; a full-buffer query found the unique run ID only on the `adbd` instrumentation-command line (PID 20863). This demonstrates the false-positive source without treating the broad JUnit failure as a pass. The process-scoped observation, exact UIDs, APK digests and cleanup are recorded in `candidate-3b-diagnostic-results/configured-logcat-moto-api33-app-uid-followup-20261122.md` (SHA-256 `BA2FB6C7FAF6CD86DF61D5864820A7A85E9E716D486FB59D6194766B2376BB67`). The Moto configured-Logcat test remains Unverified until its assertion is scoped to the emitting process.

Both diagnostic packages were uninstalled and verified absent after each Moto run; the normal `com.chimali` package remained installed. No data or Logcat buffers were cleared, and clipboard content was not accessed.

This bounded probe does not establish full diagnostic-emitter/destination coverage, iOS coverage, or release acceptance. T122 remains open.

## Retained result files

- `candidate-3b-diagnostic-results/TEST-candidate3b-isolated-api35.xml` — 2 passed.
- `candidate-3b-diagnostic-results/TEST-existing-emulator-api35.xml` — 2 passed.
- `candidate-3b-diagnostic-results/TEST-mi-a2-api29.xml` — 2 passed.
- `candidate-3b-diagnostic-results/TEST-moto-g-stylus-api33.xml` — 1 passed, 1 failed as described above.
- `candidate-3b-diagnostic-results/moto-adbd-instrumentation-logcat-line.txt` — synthetic-only instrumentation command-line record.
- `candidate-3b-diagnostic-results/direct-sink-api35-instrumentation.txt` — direct-sink instrumentation result, 1/1 passed on the isolated API 35 AVD.
- `candidate-3b-diagnostic-results/direct-sink-api35-logcat-excerpt.txt` — bounded direct-sink output excerpt from that AVD.
- `candidate-3b-diagnostic-results/direct-sink-mi-a2-api29-instrumentation.txt` — direct-sink instrumentation result, 1/1 passed on the Xiaomi Mi A2.
- `candidate-3b-diagnostic-results/direct-sink-mi-a2-api29-logcat-excerpt.txt` — bounded process-filtered output excerpt from the Mi A2.
- `candidate-3b-diagnostic-results/moto-api33-isolated-configured-logcat-probe.txt` — isolated candidate-APK rerun, filtered Logcat result, test failure and verified package cleanup; no raw Logcat retained.
- `candidate-3b-diagnostic-results/direct-sink-moto-api33-instrumentation.txt` — direct performance Logcat sink result, 1/1 passed on Moto API 33, with exact candidate APK hashes and cleanup state.
- `candidate-3b-diagnostic-results/configured-rotation-fallback-moto-api33-instrumentation.txt` — configured current/rotated crash file and stderr fallback result, 1/1 passed on Moto API 33, with exact APK hashes and cleanup state.
- `candidate-3b-diagnostic-results/startup-permission-direct-logcat-moto-api33-instrumentation.txt` — MainActivity direct Logcat warning result, 1/1 passed on Moto API 33, with exact APK hashes and cleanup state.
