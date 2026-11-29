# Bluetooth HID unsupported CTAP2 command diagnostic — candidate 3b

## Candidate identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Probe source: SHA-256 `CEAEA8F95053447BD47D5F3688F652DCEAF64D624F6401355A47DDA064EF49CA`.
- Android device-test APK: SHA-256 `815411FE2C5A27C59EF3B2D45B51706EB47694117159EB626F445849C489B955`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportUnsupportedCtap2CommandT122ProbeTest`. The test registered a synthetic session channel and encoded a marker-bearing `CTAPHID_CBOR` request with unsupported CTAP2 command `0x7E`. The report traversed the candidate parser, `processReport()`, command dispatcher and bounded request owner into the unsupported-command branch of `handleCbor()`. The fixed warning `Unsupported CTAP2 command 0x7e` appeared in the configured private writer and process Logcat. The channel ID (`21436509`) and payload marker (`534543303635`) were absent from both checked destinations.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed (3.495 s) | `candidate-3b-t122-bluetooth-hid-unsupported-ctap2-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `5124711F93EFCA4CB9807DDB54773C08B9D837A702207E06A223457BA8FBAD5D`) |
| Android 15/API 35 AOSP emulator | 1/1 passed (1.935 s) | `candidate-3b-t122-bluetooth-hid-unsupported-ctap2-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `3315A53A63A44CEC509B108B6023F3DCED62EDC1D2F8EB046D1678F2E721F9CB`) |

Sanitized output excerpts: `candidate-3b-t122-bluetooth-hid-unsupported-ctap2-api29-api35-20261125/sanitized-output-excerpts.txt` (SHA-256 `A2EBA68F61DC2B7EADD129E5752DCF4AC8FCA9B80851D92AB3346E927B778164`). Probe source is retained at `candidate-3b-t122-bluetooth-hid-unsupported-ctap2-api29-api35-20261125/BluetoothHidTransportUnsupportedCtap2CommandT122ProbeTest.kt` (SHA-256 `CEAEA8F95053447BD47D5F3688F652DCEAF64D624F6401355A47DDA064EF49CA`).

## Limits

The session/channel and wrapper were synthetic; no Bluetooth adapter, profile, host or radio was accessed. This covers the unsupported CTAP2 command branch through test-process configured writers. It does not establish actual user ceremony behavior, release/R8 routing, fallback, rotation, or other CTAP2 command branches. The API 35 cohort was an AOSP emulator, not a physical ASUS device. T122 remains open; independent semantic review is still required.
