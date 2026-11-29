# Bluetooth HID transport CTAPHID report diagnostic — candidate 3b

## Candidate and source identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Test source SHA-256 `365E118B2AF3A4F64D5A467BE43D0E53F355A67A6C68E01A4238F67AC99DD21B`.
- Android device-test APK SHA-256 `1E7675D5BAF018A32AC25B3057897CBAC8A38E93C96234F8AAA5DB99B43D459A`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportReportDiagnosticT122ProbeTest.completedCancelReportLogsCommandAndLengthWithoutChannelOrPayload`. The test initialized `Fido2Initializer`, built a synthetic complete CTAPHID_CANCEL HID report, and invoked the candidate transport's actual `processReport()` path with a test wrapper. The real transport emitted `CTAPHID cmd=0x11 payloadLen=6` to process-scoped Logcat. The private file contained no CTAPHID Debug message. Both checked destinations omitted the synthetic channel identifier (`21436507`) and the hex form of the synthetic payload (`534543303635`).

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `candidate-3b-t122-bluetooth-hid-report-diagnostic-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `81753F48DA755BA423B171E283E6B445DC89A6EAD93FE3CCB597F85103AEC544`) |
| Android 15/API 35 AOSP emulator | 1/1 passed | `candidate-3b-t122-bluetooth-hid-report-diagnostic-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `1EF2BF2E48DD25E20E4C00350650204135A3B609ECB42F13E04C6FC735FFD9A0`) |

Sanitized API 29 excerpt SHA-256 is `4696E3EB10871C9AB46FD4ACDEE4B7906EAEC0C5F309099663A2CFDB46BDE0D4`; API 35 excerpt SHA-256 is `45CE1C2B59FC7A05B84836326ECBBAB17D3B0D6D1B8E89DC65CB628BCAF57108`.

## Limits

The wrapper and report are synthetic, and no Bluetooth adapter, profile, host or radio was accessed. The CTAPHID command/payload-length label is Debug severity, so this probe confirms Logcat visibility and private-writer filtering only. It does not cover other transport report branches, release/R8 or production signing, rotated/fallback destinations, real Bluetooth behavior, or independent semantic review. T122 remains open.
