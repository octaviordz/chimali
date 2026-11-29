# Bluetooth HID wrapper initialization timeout with actual-filesDir fallback — candidate 3b

## Candidate and procedure

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`.
- Probe source, command, result, temporary R8 rules, device state, and build hashes are retained in `candidate-3b-t122-wrapper-btoff-fallback-release-api35-20261125/`.
- On the API 35 AOSP ATD emulator, instrumentation replaced the isolated diagnostic app's actual `filesDir/logs` directory with a regular-file blocker containing a synthetic sentinel, then disabled Bluetooth and invoked the real wrapper initialization path. The app's startup-configured `Fido2Initializer` writers remained in use; no writer was substituted.
- Target: non-debuggable, R8-minified/resource-shrunk `diagnosticRelease`, development-signed. A temporary diagnostic-only keep rule preserved the wrapper for the instrumentation call. This does not establish exact production R8 optimization or signing.

## Result

| Cohort | Result | Retained result |
|---|---|---|
| AOSP ATD Android 15/API 35 emulator, `emulator-5554` | 1/1 passed; 18.038 seconds | `candidate-3b-t122-wrapper-btoff-fallback-release-api35-20261125/instrumentation-result.txt` (SHA-256 in `sha256.txt`) |

The test verified that initialization failed and the local writer's fixed `CrashReportingWriter: local log unavailable` fallback appeared on captured `System.err`. The fallback omitted the synthetic sentinel, app files path, and filesystem detail. PID-scoped Logcat omitted the fixed timeout diagnostic and sentinel. The test restored the prior `logs` directory; the isolated diagnostic packages were uninstalled and Bluetooth was restored ON afterward. Raw private log and Logcat contents were not retained.

## Limits

This covers one timeout event and actual-filesDir writer fallback on one AOSP emulator. It does not establish production R8/signing, physical API 35/OEM behavior, other wrapper branches, current/rotated log behavior for other diagnostics, or live HID interaction. A separate rotation probe is recorded in `t122-bluetooth-hid-wrapper-initialize-timeout-rotation-diagnosticrelease-api35-candidate-3b349c-20261125.md`. T122 remains open.
