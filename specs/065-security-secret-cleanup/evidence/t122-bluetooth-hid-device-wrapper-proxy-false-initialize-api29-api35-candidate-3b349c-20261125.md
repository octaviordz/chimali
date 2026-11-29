# Bluetooth HID wrapper profile-proxy rejection during initialize — candidate 3b

## Candidate and invocation

- Frozen commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Frozen tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`: SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`.
- Temporary test source is retained in `candidate-3b-t122-hid-wrapper-profile-proxy-false-api29-api35-20261125/BluetoothHidDeviceWrapperInitializeFalseT122ProbeTest.kt` (SHA-256 `e9d78715f1fc367a502770a6e1d5761b338d9f5137ca0ab0590610fc16cb2bfe`) and was removed from the candidate checkout after the run.
- Command: `:feature:fido2:connectedAndroidDeviceTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperInitializeFalseT122ProbeTest'`.

## Results

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed; 0 failures/errors/skips | `candidate-3b-t122-hid-wrapper-profile-proxy-false-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `2f2a5d32d1651adebb9c623dac505651adbd5bcbaeaa8fe2b7e8e038db0c3d97`) |
| AOSP ATD x86_64 emulator, Android 15/API 35 | 1/1 passed; 0 failures/errors/skips | `candidate-3b-t122-hid-wrapper-profile-proxy-false-api29-api35-20261125/TEST-AOSP-API35.xml` (SHA-256 `98b0e78f44b8bc00d2e4ee64e8a889691c46fd298a11113b9c4537100034d2df`) |

The test intercepted `BLUETOOTH_SERVICE` with a synthetic manager and mocked adapter, reported `STATE_ON`, and made `getProfileProxy()` return `false`. It configured the candidate debug/test writer types (`PrivacyScrubbingLogWriter(LogcatWriter())` and `LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(context))`) against a unique temporary private directory, then verified the fixed ERROR in that file and a one-message increase in PID-scoped Logcat. The test asserted the fixed exception message and exactly one profile request. It did not invoke `Fido2Initializer.init()`; this is a controlled configured-writer test, not proof of initializer startup or release routing.

The observed candidate path propagates `Fido2Exception.BluetoothException("Failed to request HID proxy. Is Bluetooth on?")` from the first false return. `initialize()` therefore exits before its retry handling, despite `initMaxRetries` being three. This is a bounded behavioral observation for independent review; it is not being changed in the frozen candidate. An initial probe draft assumed the exception would be wrapped in a returned `Result` and failed when the actual exception propagated. The final probe catches and asserts that exact behavior. No candidate product source changed.

## Limits

The test used a synthetic adapter and isolated private files directory. It verifies one debug/test configured-writer route but not actual profile service behavior, physical Bluetooth state, production startup configuration, release R8/signing, rotation/fallback, or OEM behavior. It does not establish that the observed early exit is a security defect or the intended product contract; independent semantic review is needed. The temporary test was removed and the candidate checkout returned clean at the frozen commit.
