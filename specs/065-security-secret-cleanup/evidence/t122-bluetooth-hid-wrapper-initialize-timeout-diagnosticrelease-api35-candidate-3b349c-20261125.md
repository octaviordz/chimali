# Bluetooth HID wrapper initialization timeout with Bluetooth off — candidate 3b

## Candidate and procedure

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`; candidate-matched source is identified by the frozen commit.
- Probe: `candidate-3b-t122-wrapper-btoff-release-api35-20261125/BluetoothHidDeviceWrapperBluetoothOffReleaseT122ProbeTest.kt` (SHA-256 recorded in `sha256.txt`).
- Command: `candidate-3b-t122-wrapper-btoff-release-api35-20261125/command.txt`.
- On the API 35 AOSP ATD emulator, Bluetooth started ON, was disabled with `svc bluetooth disable`, and was restored to ON after the run. The test exercised the actual app Bluetooth service and wrapper without mocking. Other online devices were filtered by the test assumption and did not change state.
- The target was the non-debuggable, R8-minified/resource-shrunk `diagnosticRelease` build, development-signed. A temporary diagnostic-only keep rule preserved the wrapper for the instrumentation call; this is not exact production optimization or signing evidence.

## Result

| Cohort | Result | Retained result |
|---|---|---|
| AOSP ATD Android 15/API 35 emulator | 1/1 passed; zero failures, errors, or skips; 18.309 seconds | `candidate-3b-t122-wrapper-btoff-release-api35-20261125/TEST-emulator-5554.xml` (SHA-256 in `sha256.txt`) |
| Physical Moto G Stylus 5G (2022), Android 13/API 33 | Skipped because Bluetooth remained ON | `candidate-3b-t122-wrapper-btoff-release-api35-20261125/TEST-ZY22G3FJSX.xml` |
| Physical Mi A2, Android 10/API 29 | No result retained; the overall multi-device run stalled at a Play Protect installation dialog and was interrupted after the API 35 test completed | Not applicable |

The API 35 assertion verified that the fixed `initialize() timed out ... onServiceConnected never received` diagnostic was appended to the diagnostic app's configured private log and was absent from PID-scoped Logcat. Initialization returned a failure. The test did not claim that `getProfileProxy()` returned `false`; the observed path was the bounded callback timeout.

## Limits

This is one release-derived initialization timeout observation on one AOSP emulator. The diagnostic target used a temporary R8 keep seam and development signing; production R8/signing is unverified. No physical API 35 device, real HID host, other wrapper branches, rotation/fallback, or independent semantic review is covered. Raw private-log and Logcat contents were not retained; only the test source and sanitized XML result are retained. This evidence does not complete T122.
