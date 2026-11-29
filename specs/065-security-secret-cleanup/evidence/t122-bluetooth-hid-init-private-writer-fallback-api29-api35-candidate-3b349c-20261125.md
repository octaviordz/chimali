# Bluetooth HID CTAPHID_INIT fixed fallback when private writer fails — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production transport source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`; SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Production log-path provider: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/AndroidLogDirectoryProvider.kt`; SHA-256 `A6F3DF2A9B09570AEE889F69279D120AA497EC2B726B7A1ED14E14244D420977`.
- Candidate-source check: `git diff --name-only 3b349c903db7fa495133d29e71d9ebc802980ef0 -- app/src/main core feature/fido2/src/androidMain` returned no paths.
- Test APK `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`: SHA-256 `93680CCD0836B64DD3274E8ED6767CF77E74B3417762A43898E173275C58ACD7`.
- Test source SHA-256 `8F553C7FDEAB059CA9436FE6311D729C456CB0B88928E4D6D77D7B8FFE7E2829`.
- Command: `:feature:fido2:connectedAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.BluetoothHidTransportInitFallbackDiagnosticT122ProbeTest'`.
- Windows; Gradle 9.6.0; debug/test AndroidDeviceTest.

## Procedure and result

The test temporarily redirected `System.err` to a test-owned buffer and installed the same `LogcatWriter`, `PrivacyScrubbingLogWriter`, `AndroidLogDirectoryProvider` and `LocalCrashReportingLogWriter` types used by the FIDO initializer. A test `ContextWrapper` redirected `filesDir` to an isolated cache root, where the test made the `logs` child a regular file instead of a directory. A synthetic CTAPHID_INIT request traversed the candidate parser, dispatcher and channel allocator.

The fixed `CTAPHID_INIT: channel assigned` diagnostic appeared in configured process Logcat. The private writer's failed append produced the fixed `CrashReportingWriter: local log unavailable` fallback through `System.err`. The synthetic nonce/path marker, exception text and test path were absent from both checked destinations. The isolated cache root was deleted, `System.err` was restored, and Kermit writers were cleared in `finally`.

| Cohort | Result | Retained sanitized XML |
| --- | --- | --- |
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-bluetooth-hid-init-fallback-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `CC4D151C1FC4942472FACA22FAF067DD86A9C17048991E2F73AB57748554D4B1`) |
| Android 15/API 35 AOSP emulator | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-bluetooth-hid-init-fallback-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `381ED2486BC5327BD76F231F8DB7BFC427C04DE5ADBE3CEAEDAD0313A3B5B7F1`) |

The first attempt asserted that a regular-file blocker would fail during writer construction. It did not: the constructor sees the path as existing and the failure occurs on append. The probe was corrected to assert the write-time fallback, then passed on both cohorts. No product code was changed.

## Limits

This verifies the write-failure fallback for the candidate CTAPHID_INIT emitter using the actual transport and production `AndroidLogDirectoryProvider`, with a `ContextWrapper` directing the provider to isolated test cache data. It does not replace or corrupt the app's ordinary log directory, and therefore does not verify failure at the app's actual `filesDir/logs` location. Exact app-initializer reachability, release/R8 behavior, real Bluetooth, fallback behavior for every emitter, physical API 35, and independent semantic acceptance also remain open. The check covers the synthetic nonce and path marker only. T122 remains open.

## Supporting artifacts

- `candidate-3b-t122-bluetooth-hid-init-fallback-api29-api35-20261125/probe-test.kt` — SHA-256 `8F553C7FDEAB059CA9436FE6311D729C456CB0B88928E4D6D77D7B8FFE7E2829`.
- `candidate-3b-t122-bluetooth-hid-init-fallback-api29-api35-20261125/sanitized-output-excerpts.txt` — SHA-256 `29632828BF0331F7E1D8E3DBE4BD1B06C3DACEFFEAE6E6AFE62A285D28F01D3F`.
- `candidate-3b-t122-bluetooth-hid-init-fallback-api29-api35-20261125/build-and-device-facts.txt` — SHA-256 `DEE86B782A8079E25DBED8AE1751834959432B855FFD44CCA701011684462DB7`.
