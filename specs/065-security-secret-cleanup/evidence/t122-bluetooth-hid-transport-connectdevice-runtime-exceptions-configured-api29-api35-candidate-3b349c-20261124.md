# Bluetooth HID transport connectDevice runtime exceptions — candidate 3b

## Candidate and source identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Test source SHA-256 `6C44A44C0E9C2E898134D07B2C0D090B267157A3FEF0DA2F10C0CE36A66FC48C`.
- Android device-test APK SHA-256 `391010C1C669BD265214C576FA891CD7B72BDEF2ADCEDD49A8EB30DC070B0D08`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportConnectDeviceRuntimeExceptionT122ProbeTest`. Three tests invoked the candidate transport's actual `connectDevice()` method with the wrapper reporting a connected session, then injected marker-bearing `IllegalStateException`, `IllegalArgumentException`, and `CancellationException` values from the mocked wrapper `connect()` call. The actual transport returned the same exception object in each case. The ordinary runtime exceptions produced the fixed host-connection or invalid-request diagnostic; the `CancellationException` was converted to `Result.failure` and the calling coroutine remained active. The unique synthetic markers were absent from both configured private-file output and process-scoped Logcat.

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 3/3 passed | `candidate-3b-t122-bluetooth-hid-connectdevice-runtime-exceptions-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `C54B96BF84909A74A28A70BD42441B562948919CBBEA94B917033B008C39BBF4`) |
| Android 15/API 35 AOSP emulator | 3/3 passed | `candidate-3b-t122-bluetooth-hid-connectdevice-runtime-exceptions-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `F000DCDBA2351A50F3813134CF1B05A7B6213E08AAA5BC4D9F366B95D263A7B2`) |

Sanitized API 29 excerpt SHA-256 is `EFC05C2F380FEEF099BDDC494563F4AD4323D1950F2B2E6AB72A479FF83DFE8E`; API 35 excerpt SHA-256 is `3A393E1535AFD31DDDB09C8F6DE9437A3C3731A4D4BDB193453882B7B520050F`. Each contains only the fixed private-writer and process-Logcat messages for the three probe cases.

## Limits

The wrapper is mocked and no Bluetooth adapter, profile, host or radio was accessed. This is test-process configured-writer evidence only; it does not establish ordinary app initialization, diagnosticRelease/R8 or production signing, real Bluetooth behavior, current/rotated files, fallback, other destinations, or independent semantic review. The returned exceptions retain their synthetic causes, so this confirms only that these log destinations omitted those causes. The cancellation result should be reviewed for intended coroutine-cancellation semantics; no product source change is included. T122 remains open.
