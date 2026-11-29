# Bluetooth adapter waiter configured DEBUG destinations — candidate 3b

## Candidate and run

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothAdapterStateWaiter.kt`.
- Temporary test source: `candidate-3b-t122-adapter-waiter-turning-on-configured-output-api29-api33-api35-20261126/BluetoothAdapterStateWaiterConfiguredOutputT122ProbeTest.kt` (SHA-256 `8FF1124A71F785CB39EF61725C15F410AA9B6C561537F7607016C86208F32DD3`). The source was removed from the candidate worktree after the run.
- Command: `:feature:fido2:connectedAndroidDeviceTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.bluetooth.BluetoothAdapterStateWaiterConfiguredOutputT122ProbeTest --max-workers=1`.
- Build result: `BUILD SUCCESSFUL`; 123 actionable tasks, 9 executed and 114 up-to-date.

## Result

| Cohort | Result |
|---|---|
| Physical Mi A2, API 29 | 1/1 passed |
| Physical Moto G Stylus 5G (2022), API 33 | 1/1 passed |
| AOSP ATD emulator, API 35 | 1/1 passed |

The probe injected the synthetic adapter state sequence `TURNING_ON`, `TURNING_ON`, `ON` into the exact candidate waiter. On all three cohorts it observed exactly three state reads; each of the two fixed DEBUG retry messages appeared once in the process Logcat through `PrivacyScrubbingLogWriter(LogcatWriter())`. Neither retry message was appended to the configured `LocalCrashReportingLogWriter` file, which filters below INFO. Sanitized JUnit XML and fixed-message-only Logcat excerpts are retained in the adjacent bundle.

## Limits

This is a feature-module `androidDeviceTest` probe using candidate `androidMain` code and the candidate writer classes. It configured those writer classes directly; it did not invoke `Fido2Initializer.init()` or ordinary app startup. It used a mocked adapter, did not query or change device Bluetooth settings, and does not establish real Bluetooth/HID behavior. This is debug/test destination evidence only; it does not establish diagnosticRelease or production R8/signing behavior, physical Bluetooth transitions, or T122 semantic acceptance. It adds one bounded branch observation and does not complete T122.

## Retained artifacts

The adjacent bundle contains the probe source, sanitized JUnit XML for all three cohorts, fixed-message-only Logcat excerpts, run metadata and a SHA-256 manifest. No APK binaries or unfiltered Logcat captures are retained. The manifest records each artifact digest.
