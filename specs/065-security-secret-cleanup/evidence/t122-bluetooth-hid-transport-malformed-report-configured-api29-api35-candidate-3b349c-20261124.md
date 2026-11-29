# Bluetooth HID transport malformed report diagnostic — candidate 3b

## Candidate and source identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Test source SHA-256 `A9188C0132FBC895C14907FE858F4443F1E8A5F3A33AF9CAE72B3D3FD9882813`.
- Android device-test APK SHA-256 `0629F4FBA27513EB85D094B7A370DA77A009EB108CA38403069FDA22F24A0935`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportMalformedReportT122ProbeTest.malformedReportLogsFixedFailureWithoutRawBytes`. The test initialized `Fido2Initializer`, passed a synthetic 61-byte HID report containing marker bytes through the candidate transport's actual `processReport()` method, and observed the parser failure path. The fixed `Bluetooth HID report parsing failed` diagnostic appeared in the configured private writer and process-scoped Logcat; the synthetic marker's hex value was absent from both.

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `candidate-3b-t122-bluetooth-hid-malformed-report-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `67C2835B1DAFB9EE086A054D14C5E6505FC3B870B55BD4CD847330E23CFCE9E6`) |
| Android 15/API 35 AOSP emulator | 1/1 passed | `candidate-3b-t122-bluetooth-hid-malformed-report-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `E21B8BB87206C8E2F8174F2CDD6596A5A3E2BC4839D0B86732C5B24E9C31D58B`) |

Sanitized API 29 excerpt SHA-256 is `8CD01E57295EE999D5E921AEA7A5DF1D45EEA9D4EA95CEAEF05A6FBCAC0FBCB9`; API 35 excerpt SHA-256 is `176795C2429B294D5953115470932B69E26FE058C65CBBDDB32B112C21FD1636`.

## Limits

The report and wrapper are synthetic, and no Bluetooth adapter, profile, host or radio was accessed. This covers one parser size-failure branch through test-process configured writers only; other framing errors, current/rotated files, fallback, release/R8, other destinations and independent semantic review remain open. T122 remains open.
