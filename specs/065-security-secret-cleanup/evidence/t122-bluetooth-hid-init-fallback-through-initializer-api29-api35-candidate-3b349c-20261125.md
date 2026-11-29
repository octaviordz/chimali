# Bluetooth HID CTAPHID_INIT private-writer fallback through Fido2Initializer — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production transport source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`; SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Production log-path provider: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/AndroidLogDirectoryProvider.kt`; SHA-256 `A6F3DF2A9B09570AEE889F69279D120AA497EC2B726B7A1ED14E14244D420977`.
- Candidate-source check: `git diff --name-only 3b349c903db7fa495133d29e71d9ebc802980ef0 -- app/src/main core feature/fido2/src/androidMain` returned no paths.
- AndroidDeviceTest APK SHA-256 `912041664C89F279ACC7BEBC1073DE780269697F907EE4989C96D98716BD434F`.
- Probe source SHA-256 `71E0055E2267152D3E91602ED5179FF84EE3BFF53628AE015FA01434BB2026B8`.
- Command: `:feature:fido2:connectedAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.BluetoothHidTransportInitFallbackDiagnosticT122ProbeTest`.
- Windows; Gradle 9.6.0; debug/test AndroidDeviceTest.

## Procedure and results

The test called production `Fido2Initializer.init()` with a `ContextWrapper` whose `filesDir` pointed to an isolated cache root. The test created a regular file at that root's `logs` child to force the production `AndroidLogDirectoryProvider` / `LocalCrashReportingLogWriter` append path to fail. The wrapper returned a relaxed mock `NotificationManager` so the initializer's stale-notification cleanup could not cancel a real app notification. A synthetic CTAPHID_INIT request then traversed the candidate transport.

The initializer's fixed startup diagnostic and CTAPHID_INIT channel-assignment diagnostic reached configured process Logcat. Instrumentation assertions confirmed the private-writer fallback was `CrashReportingWriter: local log unavailable`; the synthetic nonce, path marker, isolated path, exception text, and nonce in Logcat were absent. The test restored `System.err` and Kermit writers, deleted the isolated cache root, and Gradle removed the test package after each run.

| Cohort | Result | Retained test XML |
| --- | --- | --- |
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-bluetooth-hid-init-fallback-initializer-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `458CA53FAF85993DFAB32708BBB7C6DB06F27E41BE055FCA9F44D413F08A9410`) |
| Android 15/API 35 AOSP emulator | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-bluetooth-hid-init-fallback-initializer-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `9072FB3DAADE2FD22DFC467548D7AAEE1D6A6B10FC62C4B18D35A1DA756B19B9`) |

## Limits

This tests one synthetic CTAPHID_INIT diagnostic through production Fido2Initializer writer installation and production local-writer/provider types. It does not run ChimaliApplication startup with the ordinary app context: the test substitutes an isolated files directory and mocked notification service. The actual app `filesDir/logs` was untouched. Debug/test routing only; no release/R8, real Bluetooth, physical API 35, all-emitter fallback, or independent semantic acceptance claim. T122 remains open.

## Supporting artifacts

- `candidate-3b-t122-bluetooth-hid-init-fallback-initializer-api29-api35-20261125/probe-test.kt` — SHA-256 `71E0055E2267152D3E91602ED5179FF84EE3BFF53628AE015FA01434BB2026B8`.
- `candidate-3b-t122-bluetooth-hid-init-fallback-initializer-api29-api35-20261125/sanitized-output-excerpts.txt` — SHA-256 `9C38A3E73445F2BBABC9A53BD5F8E104F3C45831EDC7090EA03C53EBA7341B15`.
- `candidate-3b-t122-bluetooth-hid-init-fallback-initializer-api29-api35-20261125/build-and-device-facts.txt` — digest pinned in `evidence/index.md`.
