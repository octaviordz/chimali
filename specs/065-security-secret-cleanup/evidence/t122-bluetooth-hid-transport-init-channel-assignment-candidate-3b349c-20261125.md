# Bluetooth HID CTAPHID_INIT channel-assignment diagnostic — candidate 3b

## Candidate identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Probe source: SHA-256 `4013946AC3414804DB0722829B4FDB3E05959D4DCD46DD640BE2C5700AF935BD`.
- Android device-test APK: SHA-256 `02DD05D4F5303A70A0E6548A8B35E2103FDE9C6C0EFCDCE8C7B5A9706E8651F9`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportInitDiagnosticT122ProbeTest`. The test encoded a CTAPHID_INIT request on the broadcast channel with an eight-byte synthetic nonce and passed it through the candidate parser, `processReport()`, command dispatcher, CID allocation, and INIT handler. The fixed `CTAPHID_INIT: channel assigned` diagnostic appeared in configured private output and process Logcat. Broadcast CID `FFFFFFFF` and nonce marker `5345433036357A7A` were absent from both destinations.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed (3.152 s) | `candidate-3b-t122-bluetooth-hid-init-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `8A7706AE327534E5C9781F90737B3F031B90074686160601738211BFD30F050E`) |
| Android 15/API 35 AOSP emulator | 1/1 passed (1.924 s) | `candidate-3b-t122-bluetooth-hid-init-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `E273BC11728927405D4BC01E1E1EB8992AD98EA56174AC996102FB60D69EC9A8`) |

Sanitized output excerpts: `candidate-3b-t122-bluetooth-hid-init-api29-api35-20261125/sanitized-output-excerpts.txt` (SHA-256 `CF772184581E5162A31C0D96E9E58C26B1551AC9F5F6D560434E0904E7EDA030`). Probe source is retained at `candidate-3b-t122-bluetooth-hid-init-api29-api35-20261125/BluetoothHidTransportInitDiagnosticT122ProbeTest.kt` (SHA-256 `4013946AC3414804DB0722829B4FDB3E05959D4DCD46DD640BE2C5700AF935BD`).

## Limits

The request/session and wrapper were synthetic. The transport had no active HID sender, so the outbound INIT response handoff was not verified. No Bluetooth adapter, profile, host or radio was accessed. This covers the INIT channel-assignment diagnostic through test-process configured writers, not real callback behavior, release/R8 routing, fallback, rotation, or other commands. The API 35 cohort was an AOSP emulator. T122 remains open; independent semantic review is still required.
