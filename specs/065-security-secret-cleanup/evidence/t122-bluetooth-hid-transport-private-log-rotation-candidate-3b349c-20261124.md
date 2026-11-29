# Bluetooth HID transport diagnostic after private-log rotation — candidate 3b

## Candidate identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Probe source: SHA-256 `F8EF3F964071FFF04A687CEF68E7532BDAC7854657D7CB0FFF7D096594C5F605`.
- Android device-test APK: SHA-256 `E1084F8A0DDEE1109D9CA33A2057F9C90FE9CB3097FD730EB57C63B37BC4B8B3`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportRotationT122ProbeTest`. After `Fido2Initializer` configured the actual app-private crash-log writer, the probe backed up the existing current and rotated log files, placed a synthetic oversized fixture (5 MiB + 1 byte) at the current-log path, and passed a malformed 61-byte synthetic report through the candidate transport's real `processReport()` method. The writer rotated the oversized file and wrote the fixed parser-failure diagnostic into the new current file. Process Logcat also contained the fixed diagnostic. The synthetic marker was absent from the captured current output, fixture backup, and process Logcat. The `finally` block restored the original current and backup files byte-for-byte; raw private logs and full raw Logcat were not retained.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed (4.215 s) | `candidate-3b-t122-bluetooth-hid-rotation-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `5266043CE5E81BB3AE49F0A3DF3A2620BEB75C1346F43D78FFDE0887DD5CA229`) |
| Android 15/API 35 AOSP emulator | 1/1 passed (2.018 s) | `candidate-3b-t122-bluetooth-hid-rotation-api29-api35-20261124/TEST-API35-AOSP-emulator.xml` (SHA-256 `16B80033EBF069C64AFCE7BEDAAE20FF3A60218CCC252A27B7D6AEB3046CCAC4`) |

Sanitized output excerpts: `candidate-3b-t122-bluetooth-hid-rotation-api29-api35-20261124/sanitized-output-excerpts.txt` (SHA-256 `A74635919F673D686B0B22CF9726C8A2F1A232872C51600E0061A3DE3A243D6C`). Probe source is retained at `candidate-3b-t122-bluetooth-hid-rotation-api29-api35-20261124/BluetoothHidTransportRotationT122ProbeTest.kt` (SHA-256 `F8EF3F964071FFF04A687CEF68E7532BDAC7854657D7CB0FFF7D096594C5F605`).

## Limits

The wrapper, malformed report, and oversized fixture were synthetic. No Bluetooth adapter, profile, host, or radio was accessed. The API 35 cohort was an AOSP emulator, not a physical ASUS device. This establishes one parser-failure diagnostic reaching the new current private file after the configured writer rotates an oversized file, plus its Logcat output, in test-process configured writers. It does not cover release/R8 routing, app fallback behavior, concurrent writes, OEM rotation behavior, other emitters, or the remaining T122 source/destination inventory. T122 remains open; independent semantic review is still required.
