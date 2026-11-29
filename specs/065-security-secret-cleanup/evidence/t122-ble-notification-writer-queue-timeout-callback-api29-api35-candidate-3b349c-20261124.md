# T122 BleNotificationWriter queue and timeout branches — API 29/API 35 — 2026-11-24

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleNotificationWriter.kt`, candidate SHA-256 `2f3b4c21cfa5c8675e12a700c128c0da99d3f4fe0ef2c5641695148ff79f5996`.
- Temporary probe source: `candidate-3b-t122-ble-notification-writer-extra-api29-api35-20261124/probe-source.kt`, SHA-256 `F8414FDBE28AA5F4BF670DB283A0B4E68D7254FF0A2154C081383CEAA876E23D`. The temporary source was used only in `androidDeviceTest`; it does not change the frozen product candidate.

## Branches and results

The probe initialized `Fido2Initializer` writers and used a fake notification sender with unique synthetic payload/exception markers. One test passed on physical Xiaomi Mi A2/API 29 and one on API 35 AOSP Android Test Device emulator. Both XML reports show 1 test, 0 failures, 0 errors, 0 skipped.

- Keepalive coalescing and suppression during response delivery each produced their fixed DEBUG message in process Logcat.
- Queue overflow produced the fixed warning in private crash output and process Logcat; the only interpolated values were `1026 + 68 > 1026` byte counts.
- A throwing delivery callback produced the fixed error in private crash output and process Logcat.
- With a successful initiation but no completion callback, the five-second writer timeout produced the fixed `Notification timed out after 5000ms` error in private crash output and process Logcat.
- The unique marker was absent from captured process Logcat and the configured private output, as asserted by the test.

Retained cohorts:

| Cohort | Result XML SHA-256 | Sanitized output excerpt SHA-256 |
|---|---|---|
| Mi A2, Android 10/API 29 | `2C683077E49A5ED6E5A2DB11AAE6A1789386FC5542A6EB6B5D80F2FA411EE8A1` | `9E02211FA07AAE5E21104171E90F7A6B2B8F8CCB35506D8B4985BF38073514DA` |
| API 35 AOSP emulator | `D992CD641E3FC46F961FDCC2813B0A08AFEE9A5B6E928CC79A700852667D5C55` | `23AFFE6E2AAAB1961ECCE7FDEB478B332DEE1DFD49570A2FD7B45AE73821DE12` |

The output excerpts retain only fixed writer messages and bounded byte counts. `PRIVATE_FILE:` records are selected lines read from the configured crash file; `PROCESS_LOGCAT:` records are selected lines from the test process log. The test relayed those already-filtered lines under a dedicated capture tag after asserting marker absence.

## Limits

This closes the configured debug/test destination gap for the listed `BleNotificationWriter` branches on these two cohorts. The sender is synthetic; this does not exercise real GATT delivery, establish production release/R8/signing behavior, test crash-log rotation/fallback, or cover other OEM/API variations. T122 remains open.
