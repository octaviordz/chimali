# Bluetooth HID CTAPHID_INIT response handoff and diagnostic redaction — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production transport source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`; SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Candidate-source check: `git diff --name-only 3b349c903db7fa495133d29e71d9ebc802980ef0 -- app/src/main core feature/fido2/src/androidMain` returned no paths.
- Test APK: `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`; SHA-256 `5418BFB7920CC6B81ABF8EAB0A9B5333A56957528078441E6FC1B23DB7018343`.
- Test source SHA-256 `B7A59B4F3EE1C613CF8DF232BD934B9CFCAC8A84E3D9C1EB70B32B7A0DD2E982`.
- Build ran on Windows with Gradle 9.6.0 using `:feature:fido2:connectedAndroidTest`, filtered to `BluetoothHidTransportInitHandoffDiagnosticT122ProbeTest`.

## Procedure and result

The instrumentation test sent a synthetic CTAPHID_INIT request through the candidate parser, transport dispatcher, channel allocator and production HID report queue. A mocked `BluetoothHidDeviceWrapper.sendReport` captured the outbound report. The test decoded that report and verified it was a CTAPHID_INIT response, echoed the synthetic eight-byte request nonce on the protocol wire, and contained an allocated non-broadcast CID. It then checked that the fixed `CTAPHID_INIT: channel assigned` diagnostic reached the configured private writer and process-scoped Logcat while the nonce and allocated CID were absent from both diagnostic destinations.

| Cohort | Result | Retained sanitized XML |
| --- | --- | --- |
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-bluetooth-hid-init-handoff-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `4054812138DF6529E4C47CB14920B3DBCC29F971834F6C66DFC2DED3B02C2478`) |
| Android 15/API 35 AOSP emulator | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-bluetooth-hid-init-handoff-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `6E5D617546AEB1EC9D1E136CD57E4A99FA1E0C13FE0F25E38AC79733F489F92C`) |

The first instrumentation attempt failed JUnit test-class validation because the temporary test method inferred a non-Unit return type. The test signature was corrected, and the final run passed on both cohorts; the initial runner error did not execute the probe assertions.

## Limits

The sender API was a mock that captured the report; no physical Bluetooth profile, host, radio, or real `sendReport` platform call was involved. This is debug/test instrumentation, not release/R8 evidence. It covers only the CTAPHID_INIT branch and the configured private writer plus process Logcat. It does not cover crash-file rotation/fallback, other branches, physical API 35, OEM behavior, or independent semantic acceptance. The response and synthetic nonce were not retained; only sanitized XML, test source, device/build facts, and assertion summary are pinned.

T122 remains open.

## Supporting artifacts

- `candidate-3b-t122-bluetooth-hid-init-handoff-api29-api35-20261125/probe-test.kt` — SHA-256 `B7A59B4F3EE1C613CF8DF232BD934B9CFCAC8A84E3D9C1EB70B32B7A0DD2E982`.
- `candidate-3b-t122-bluetooth-hid-init-handoff-api29-api35-20261125/sanitized-output-excerpts.txt` — SHA-256 `4466F3D157D73A5532B2FBBA0F495319B730AE689704A51060891128B20BECE4`.
- `candidate-3b-t122-bluetooth-hid-init-handoff-api29-api35-20261125/build-and-device-facts.txt` — SHA-256 `466F924E144D788DA62E43543D9F59E3CE08C0544B7DDC25405E476C044269DE`.
