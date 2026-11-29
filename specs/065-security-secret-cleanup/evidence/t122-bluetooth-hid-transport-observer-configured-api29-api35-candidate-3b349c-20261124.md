# Bluetooth HID transport connection observer diagnostics — candidate 3b

## Candidate and source identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Test source SHA-256 `CAFCC378E15EE21FE2BF1545761CC78C43EAA2A516F21057751A946019B9D7E0`.
- Android device-test APK SHA-256 `74164D1EA86084A60715CF352BD267C8019F4B2D423FBE298C3ECA34011CE648`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportObserverDiagnosticsT122ProbeTest.observerEmitsFixedStateAndPrewarmFailureDiagnostics`. The test initialized `Fido2Initializer` in the instrumentation process, attached the actual transport observer to a synthetic `StateFlow`, emitted Idle, Advertising, Error-with-marker and Connected states, and made the mocked user-verification service throw a marker-bearing `IllegalStateException` during availability pre-warm.

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `candidate-3b-t122-bluetooth-hid-observer-diagnostics-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `DF992DD4EAA4BC3C9C697CEC169BF850EA36241837EFD8E07FB53A4DE1AE5B1F`) |
| Android 15/API 35 AOSP emulator | 1/1 passed | `candidate-3b-t122-bluetooth-hid-observer-diagnostics-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `0AF49D2B24B1CFBC67C34EEAD400C4573337B4237F4DC61A9AC55EFDC92C3AB4`) |

The configured private writer contained only the fixed Error, Connected and pre-warm warning messages; Debug-only Idle and Advertising labels did not appear there. Process-scoped Logcat contained all five fixed labels, including Idle and Advertising. The synthetic state message and exception marker were absent from both destinations. Sanitized API 29 excerpt SHA-256 is `FC852375FEE13D16474B30CB8DE07F9DB4DB3BC82C787E953ACC5D595D536CF5`; API 35 excerpt SHA-256 is `EBDA8B9E53466C1A52A16B959F32ACAB5A892B8CE3442362A39B93490E307BDA`.

## Limits

The wrapper, state transitions and user-verification service are synthetic. This does not establish real Bluetooth behavior, ordinary app initialization, diagnosticRelease/R8 or production signing, other observer branches, current/rotated crash files, fallback, other destinations or independent semantic review. T122 remains open.
