# Bluetooth HID transport disconnect IllegalStateException diagnostic — candidate 3b

## Candidate and source identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Test-only source SHA-256 `5FBA3E9C476160E3E3B1A2BAEB580368D01EF9E815F15352F6F2E9C9F568B6FC`.
- Android device-test APK SHA-256 `C4BD25BB72D302C22DC3D81E892BC1656E13D19E22CF922BB5B2A1F6A3A4E3A2`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportDisconnectIllegalStateT122ProbeTest.unregisterIllegalStateEmitsOnlyFixedConfiguredDiagnostics`. The test initialized `Fido2Initializer` in the instrumentation process, used the actual candidate transport, and made the mocked wrapper throw a synthetic marker-bearing `IllegalStateException` from `unregisterApp()`. The test asserted the fixed `Transport disconnect failed` result, the fixed `Bluetooth HID transport disconnect failed` diagnostic in the configured private log and process-scoped Logcat, and absence of the synthetic marker and `password=` from both destinations. No Bluetooth adapter, profile, host, or radio was accessed.

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `candidate-3b-t122-bluetooth-hid-transport-disconnect-illegalstate-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `12104D7FC71214144A0EEEDB1ABF64A4842B38F0F760E31CC3D4481DCE837E0A`) |
| Android 15/API 35 AOSP emulator | 1/1 passed | `candidate-3b-t122-bluetooth-hid-transport-disconnect-illegalstate-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `377D2284934EC146FD15D0DC73E0D016309C02B5A22849D315C61DBC48CCF0D7`) |

Sanitized output excerpts are retained in the same bundle: API 29 SHA-256 `DE90BE4C81D9040A99305E2F106D387900A3CCE9697B9FFC004E2F01EE855320`; API 35 SHA-256 `8C9850A6F08B536F39031DC3C4559327B58C721395161A46A5B5B84BF7A77D85`. The source is `BluetoothHidTransportDisconnectIllegalStateT122ProbeTest.kt` (SHA-256 `5FBA3E9C476160E3E3B1A2BAEB580368D01EF9E815F15352F6F2E9C9F568B6FC`).

## Limits

This adds only the synthetic `unregisterApp()` IllegalStateException catch path through debug/test configured writers. It does not establish actual unregistration behavior, ordinary app initialization, diagnosticRelease/R8 or production signing, real Bluetooth/OEM behavior, other disconnect failures, current/rotated crash files, fallback, other emitters, or independent semantic review. The transport disposition remains Limited and T122 remains open.
