# Bluetooth HID CTAP ceremony timeout diagnostic — candidate 3b

## Candidate identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Probe source: SHA-256 `479B37A9ED234449EE777E6F7AB0C1DD5687BC20183D9279F727325789D77E73`.
- Android device-test APK: SHA-256 `66BD43D71DC333B7058C774EFC53589A387CBDEBACF854F7B0900310E78D9137`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportCeremonyTimeoutT122ProbeTest`. The test registered a synthetic session channel, encoded a marker-bearing CTAPHID_CBOR/GET_INFO request, set the candidate's internal ceremony timeout seam to zero milliseconds, and passed the report through the actual parser, `processReport()`, dispatcher and request owner. The expired-budget path emitted the fixed warning `CTAP ceremony exceeded its admission deadline` to configured private output and process Logcat. Channel ID (`2143650A`) and payload marker (`534543303635`) were absent from both checked destinations.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed (3.330 s) | `candidate-3b-t122-bluetooth-hid-ceremony-timeout-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `91A7418B75D36D43E61A0B968DD2148BB4E19488F4297850ABF82C6F107DAD52`) |
| Android 15/API 35 AOSP emulator | 1/1 passed (1.993 s) | `candidate-3b-t122-bluetooth-hid-ceremony-timeout-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `30AE15AE5CA8B6B02D46ABDB3BA75450D5B365E6116B1A5917CB9ADA95040E17`) |

Sanitized output excerpts: `candidate-3b-t122-bluetooth-hid-ceremony-timeout-api29-api35-20261125/sanitized-output-excerpts.txt` (SHA-256 `4F0AC0848F8010A07AC7160363B18C8DBCFB8E8101F9560F79EE8005A16B9933`). Probe source is retained at `candidate-3b-t122-bluetooth-hid-ceremony-timeout-api29-api35-20261125/BluetoothHidTransportCeremonyTimeoutT122ProbeTest.kt` (SHA-256 `479B37A9ED234449EE777E6F7AB0C1DD5687BC20183D9279F727325789D77E73`).

## Limits

The zero-millisecond timeout seam deterministically tests an already-expired admission budget; it does not measure a naturally elapsed ceremony or prove the credential handler ran. The request/session and wrapper were synthetic, no active HID sender was used, and no Bluetooth, release/R8, fallback or rotated-file behavior is claimed. The API 35 cohort was an AOSP emulator. T122 remains open; independent semantic review is still required.
