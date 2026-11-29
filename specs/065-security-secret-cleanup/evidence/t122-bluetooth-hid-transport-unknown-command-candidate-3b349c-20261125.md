# Bluetooth HID unknown command diagnostic — candidate 3b

## Candidate identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Probe source: SHA-256 `3A3A6A23E25C4865703083361447D7C2D5E463F5E69B1A6C8176A568B339169C`.
- Android device-test APK: SHA-256 `290B3AA7967E1AA97692A185C173C9BFCFB3F1CDD663095B99ABAFCE23606E7D`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportUnknownCommandT122ProbeTest`. The test registered a synthetic session channel, encoded an unknown CTAPHID command (`0x23`) with a marker-bearing payload, then passed the frame through the candidate parser and actual `BluetoothHidTransportImpl.processReport()` and dispatcher. The fixed warning `Unknown CTAPHID command 0x23` appeared in the configured private writer and process Logcat. The channel ID (`21436508`) and payload marker (`534543303635`) were absent from both checked destinations.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed (3.353 s) | `candidate-3b-t122-bluetooth-hid-unknown-command-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `D91BA8E7C908DE90D552BE04769BE66597608CEE9B527674E31E22E350CE1EF3`) |
| Android 15/API 35 AOSP emulator | 1/1 passed (1.734 s) | `candidate-3b-t122-bluetooth-hid-unknown-command-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `F82291A2E34534FFDF500C1EBB2DA9C5D61D3FB9623F607C9790719BD7820AD9`) |

Sanitized output excerpts: `candidate-3b-t122-bluetooth-hid-unknown-command-api29-api35-20261125/sanitized-output-excerpts.txt` (SHA-256 `A4CFF96A10EA6CC1791CD6FBE8ED40D39785125F960C5FF540CF51D9E17CEA7A`). Probe source is retained at `candidate-3b-t122-bluetooth-hid-unknown-command-api29-api35-20261125/BluetoothHidTransportUnknownCommandT122ProbeTest.kt` (SHA-256 `3A3A6A23E25C4865703083361447D7C2D5E463F5E69B1A6C8176A568B339169C`).

## Limits

The session/channel and wrapper were synthetic; no Bluetooth adapter, profile, host or radio was accessed. This covers one unknown-command dispatch branch through test-process configured writers. It does not establish real callback behavior, release/R8 routing, fallback, rotation, or the other CTAPHID/CTAP2 command branches. The API 35 cohort was an AOSP emulator, not a physical ASUS device. T122 remains open; independent semantic review is still required.
