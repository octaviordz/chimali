# Bluetooth HID CTAPHID_INIT rotation and response handoff — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production transport source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`; SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Candidate-source check: `git diff --name-only 3b349c903db7fa495133d29e71d9ebc802980ef0 -- app/src/main core feature/fido2/src/androidMain` returned no paths.
- Test APK `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`: SHA-256 `C84075347EFEDA4D19FFCDD9E791D80AA6087A3024B061BEA24A31FBE8352A91`.
- Probe source SHA-256 `A0B687F6F47B137340FB2A0F54033902A653B7B03B18571184C6B223A9FBF1D5`.
- Command: `:feature:fido2:connectedAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.BluetoothHidTransportInitRotationHandoffDiagnosticT122ProbeTest'`.
- Windows; Gradle 9.6.0; debug/test AndroidDeviceTest.

## Procedure and result

The temporary test backed up the current private crash log and its `.bak`, then filled the current file with a synthetic 5 MiB + 1 byte fixture to force the configured writer's rotation threshold. It sent a synthetic broadcast-channel CTAPHID_INIT report through the candidate parser, dispatcher and channel allocator. One response packet traversed the production report queue and was captured by a mocked `BluetoothHidDeviceWrapper.sendReport` callback.

The captured packet decoded as a CTAPHID_INIT response, echoed the synthetic request nonce on the protocol wire, and carried an allocated non-broadcast CID. The fixed `CTAPHID_INIT: channel assigned` diagnostic appeared in the rotated-in current private file and process-scoped Logcat. The nonce and allocated CID were absent from the new current output, the rotated backup fixture, and checked Logcat. The test restored the original current and backup bytes in `finally` cleanup.

| Cohort | Result | Retained sanitized XML |
| --- | --- | --- |
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-bluetooth-hid-init-rotation-handoff-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `E1E125F10ADFCD55F157A13B4A03AD2840E96F5BE7E312E0BA8608ADBA87DCFF`) |
| Android 15/API 35 AOSP emulator | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-bluetooth-hid-init-rotation-handoff-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `FBCF6D44D98CF711D6F050F62C4A4A7C819B9973742B2F5E04CD12724CFB7C86`) |

## Limits

This is a synthetic request with a mocked wrapper sender; no real Bluetooth profile, host, radio or platform `sendReport` call was involved. The observation is debug/test instrumentation, not release/R8 evidence. It adds rotation coverage for this one INIT diagnostic branch and destination. It does not establish fallback behavior, other emitter branches, physical API 35, OEM behavior, or independent semantic acceptance. The private test log fixture was restored and the test package was absent after the run. T122 remains open.

## Supporting artifacts

- `candidate-3b-t122-bluetooth-hid-init-rotation-handoff-api29-api35-20261125/probe-test.kt` — SHA-256 `A0B687F6F47B137340FB2A0F54033902A653B7B03B18571184C6B223A9FBF1D5`.
- `candidate-3b-t122-bluetooth-hid-init-rotation-handoff-api29-api35-20261125/sanitized-output-excerpts.txt` — SHA-256 `4331CC1302A42C7815FD7D083E873DAADAD1A8C6904EA5D18B9CCEBFD2AF7744`.
- `candidate-3b-t122-bluetooth-hid-init-rotation-handoff-api29-api35-20261125/build-and-device-facts.txt` — SHA-256 `74AAD2E99C052BA28AD26AD3BA56F3DE531467D97D45BAC518166E9C8A65268A`.
