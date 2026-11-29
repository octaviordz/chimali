# Bluetooth HID transport registration IllegalStateException diagnostic — candidate 3b

## Candidate and source identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Test-only source SHA-256 `66D0AD344A0B7D73DE4433901F186F7B96E4335E6596BB8AD4C1EE25F22D7E3F`.
- Android device-test APK SHA-256 `B9212E78FB5A22DBF79E7F42935F3E4DE4E04565FEEE9F001DBE42AC0D7A40C4`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportRegisterIllegalStateT122ProbeTest.registerIllegalStateEmitsOnlyFixedConfiguredDiagnostics`. The test initialized `Fido2Initializer` in the instrumentation process, used the actual candidate `BluetoothHidTransportImpl`, returned synthetic success from wrapper initialization, and injected a marker-bearing `IllegalStateException` from `registerApp()`. It asserted the fixed `Failed to start HID transport` result, fixed `Bluetooth HID transport could not start` diagnostic in the configured private log and process-scoped Logcat, and absence of the synthetic marker and `password=` from both destinations. Wrapper calls were mocked; no Bluetooth adapter, profile, host, or radio was accessed.

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `candidate-3b-t122-bluetooth-hid-transport-register-illegalstate-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `63CF375CECE7DBB346B77AAA934227528B4A0BB4FA2F636E4B49FCD3C7EA22F3`) |
| Android 15/API 35 AOSP emulator | 1/1 passed | `candidate-3b-t122-bluetooth-hid-transport-register-illegalstate-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `B4F298A326588D9A0E0802090604896B7E07F65724D5E57A497CB0380371683F`) |

Sanitized output excerpts are retained in the same bundle: API 29 SHA-256 `85434AA9E1D915BA02016D6B66700BAE2C1A0EA54867A7C01823EC0384517CCA`; API 35 SHA-256 `F065E4360448E4553BAB84658C63305BD9DD494D11A540640E7247DE98DD45C3`. The source is `BluetoothHidTransportRegisterIllegalStateT122ProbeTest.kt` (SHA-256 `66D0AD344A0B7D73DE4433901F186F7B96E4335E6596BB8AD4C1EE25F22D7E3F`).

## Limits

This adds only the synthetic `registerApp()` IllegalStateException callsite through debug/test configured writers. It does not establish actual registration behavior, ordinary app initialization, diagnosticRelease/R8 or production signing, profile/OEM behavior, host/cancellation branches, current/rotated crash files, fallback, other emitters, or independent semantic review. The transport disposition remains Limited and T122 remains open.
