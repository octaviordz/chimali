# Bluetooth HID transport IllegalStateException diagnostic — candidate 3b

## Candidate and source identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Test-only source SHA-256 `892C6BD50B1622979BF285442712A27F7A2F0D52DC2137AF133751DA8FEA5BA9`.
- Android device-test APK SHA-256 `7132EB9F81EDBE913077D0AB033C507F953D32B39FC6B3850AC1AE2E95C3D9B9`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportIllegalStateT122ProbeTest.initializeIllegalStateEmitsOnlyFixedConfiguredDiagnostics`. The test initialized `Fido2Initializer` in the instrumentation process and used the actual candidate `BluetoothHidTransportImpl` with a mocked wrapper and unrelated collaborators. The wrapper's `initialize()` returned a synthetic `IllegalStateException("password=<marker>")`; the test asserted the fixed `Failed to start HID transport` result, the fixed `Bluetooth HID transport could not start` diagnostic in the configured private log and process-scoped Logcat, and absence of the synthetic marker and `password=` from both destinations. No Bluetooth adapter, profile, host, or radio was accessed.

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `candidate-3b-t122-bluetooth-hid-transport-illegalstate-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `80CCEBABEFE6C3DF240561FEB324D836113D81901CDD2E084C82D5FE095A6220`) |
| Android 15/API 35 AOSP emulator | 1/1 passed | `candidate-3b-t122-bluetooth-hid-transport-illegalstate-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `163463791CD5E2E40BF6C9B6B864479481B6EF5FC0125E7EEC09E227F8B28B56`) |

Sanitized excerpts are retained in the same bundle: API 29 SHA-256 `0AF6FC0A7FE724C8E0EED9C15A01B8DD9273BF2358C2C82A07F8B345D5F09D83`; API 35 SHA-256 `70FBF557A54AB95BB55E128DBF5AD0DE08EF982D975959AC9E1DCEC8D128F772`. The source is `BluetoothHidTransportIllegalStateT122ProbeTest.kt` (SHA-256 `892C6BD50B1622979BF285442712A27F7A2F0D52DC2137AF133751DA8FEA5BA9`).

## Limits

This adds only the synthetic `initialize()` IllegalStateException branch through the debug/test configured writers. The configured logger was initialized from the test process; this does not establish ordinary app initialization, diagnosticRelease/R8 or production signing, registration failure, host/cancellation paths, actual Bluetooth/OEM behavior, current/rotated crash-file behavior, fallback, other emitters, or independent semantic review. The transport's semantic disposition remains Limited and T122 remains open.
