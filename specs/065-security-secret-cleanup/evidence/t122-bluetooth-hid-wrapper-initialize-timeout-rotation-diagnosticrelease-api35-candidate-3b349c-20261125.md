# Bluetooth HID wrapper initialization timeout with crash-log rotation — candidate 3b

## Candidate and procedure

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`.
- Test source, command, result, temporary diagnostic R8 rules, device state and build hashes are retained in `candidate-3b-t122-wrapper-btoff-rotation-release-api35-20261125/`.
- The API 35 AOSP ATD emulator was the only test target. Bluetooth was disabled for the test and restored ON afterward. The test seeded only the isolated diagnostic app's private crash log with a synthetic sentinel and filler larger than the writer's 5 MiB rotation threshold, then invoked the real wrapper initialization path with Bluetooth off.
- Target: non-debuggable, minified/resource-shrunk `diagnosticRelease`, development-signed. A temporary diagnostic-only keep rule preserved `BluetoothHidDeviceWrapper` for the instrumentation call. The rule is retained with the probe; this is not exact production R8 or signing evidence.

## Result

| Cohort | Result | Retained result |
|---|---|---|
| AOSP ATD Android 15/API 35 emulator, `emulator-5554` | 1/1 passed; 18.167 seconds | `candidate-3b-t122-wrapper-btoff-rotation-release-api35-20261125/instrumentation-result.txt` (SHA-256 in `sha256.txt`) |

Assertions verified that the writer rotated the oversized current file to `fido2_crash_log.bak`, retained the synthetic sentinel in that backup, wrote the fixed `initialize() timed out ... onServiceConnected never received` diagnostic to the new current log, omitted the sentinel from the new current file, and omitted both the diagnostic and sentinel from PID-scoped Logcat. No raw log contents were retained.

## Limits

This covers one timeout event and writer rotation path on one AOSP emulator. The wrapper keep seam and development signing prevent a production R8/signing claim. It does not cover write-failure fallback, physical API 35/OEM behavior, real HID host behavior, other wrapper branches, or independent review. T122 remains open.
