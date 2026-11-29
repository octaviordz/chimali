# Bluetooth HID transport connectDevice permission failure — candidate 3b

## Candidate and source identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Test source SHA-256 `9897CCAFBF8904994E5F615284774451A7780418C5E6F0008DC50AB06BCDB56A`.
- Android device-test APK SHA-256 `7D990D8CE7E7BCE73B35A680B3714FDD5EA1D737050D1192C278DF7FD01D2E56`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportConnectDevicePermissionT122ProbeTest.startupPermissionFailureLogsFixedHostAndTransportDiagnostics`. The test initialized `Fido2Initializer` in the instrumentation process, invoked the candidate transport's actual `connectDevice()` method, and configured the wrapper mock to return a synthetic `BluetoothPermissionDenied` with a marker-bearing `SecurityException` cause. The method returned the expected fixed-message failure; both fixed transport/host diagnostics appeared in the configured private log and process-scoped Logcat, and the marker/exception text was absent from both log destinations.

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `candidate-3b-t122-bluetooth-hid-transport-connectdevice-permission-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `C5BBAA2E78EE7151154EE4C0D60694A464E86616A7307090043E3A9698035EB9`) |
| Android 15/API 35 AOSP emulator | 1/1 passed | `candidate-3b-t122-bluetooth-hid-transport-connectdevice-permission-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `497F61ADE87B6EF2B1B1DCFED25AD967AAB9AC73CD9A6B695B5F789EBB28A70E`) |

Sanitized API 29 output excerpt SHA-256 is `046B746230D06CAF05DCAB00AD424715B4B6D2D01AE02D755308C690B87CFD4F`; API 35 excerpt SHA-256 is `BE91A58B284E3B192FDF438AD03642F8248EA71A81EE970B2BE0F2CADD07D337`. Both contain only the fixed diagnostics from the private writer and process Logcat.

## Review boundary and limits

The returned `BluetoothPermissionDenied` retains the original synthetic `SecurityException` as its cause. This probe demonstrates that these two checked log destinations did not emit the cause; it does not establish that every consumer of the returned error avoids exposing it. The result is ignored by the current `Fido2HomeViewModel.connectDevice()` call path; `ProcessTransportSelection` returns the result to its caller, so downstream handling remains a semantic-review question.

The wrapper is mocked. This test does not establish actual Bluetooth adapter/profile/radio behavior, ordinary app initialization, diagnosticRelease/R8 or production-signing behavior, other error consumers, current/rotated crash files, fallback, other emitters, or independent semantic review. T122 remains open.
