# Bluetooth HID wrapper proxy-unavailable WARN destination — candidate 3b

## Candidate and procedure

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`, candidate-matched SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`.
- Probe source: `candidate-3b-t122-wrapper-proxy-unavailable-release-api29-api35-20261125/BluetoothHidDeviceWrapperDiagnosticReleaseProxyUnavailableT122Test.kt`, SHA-256 `A4D848B978D6BA8DF023CE12F31FCB2580C97C693AD2CB9C31C54C2A712C6223`.
- Command: see `candidate-3b-t122-wrapper-proxy-unavailable-release-api29-api35-20261125/command.txt`.
- The test created a BluetoothDevice through the system adapter using a synthetic locally administered address and passed it to the candidate `connect(BluetoothDevice)` method while the wrapper HID proxy remained null. The method returned false and emitted the fixed WARN. It did not query bond state, pair/connect a host, register a profile, or alter Bluetooth settings.
- Target: non-debuggable, R8-minified/resource-shrunk `diagnosticRelease`, development-signed; not the production-signed APK. A temporary keep rule preserved the wrapper for the test call and was removed after the run.

## Results

| Cohort | Result | Retained result |
|---|---|---|
| Physical Mi A2, Android 10/API 29 | 1/1 passed; no failures, errors, or skips | `candidate-3b-t122-wrapper-proxy-unavailable-release-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `D073C06A2B08AED2C0E8CED4614EB5420BF2333D16DA7A06BA2002547E8004D3`) |
| AOSP ATD emulator, Android 15/API 35 | 1/1 passed; no failures, errors, or skips | `candidate-3b-t122-wrapper-proxy-unavailable-release-api29-api35-20261125/TEST-AOSP-API35.xml` (SHA-256 `6D0D1B8D98F8FBEB9BD7C25D447B4C3186E70D9FCB72117CBCCBB494D4F353CD`) |

Assertions verified that `connect: HID device proxy not available` reached `filesDir/logs/fido2_crash_log.txt`, while the synthetic address was absent. The fixed WARN and address were both absent from target-PID Logcat. `assertion-summary.txt` (SHA-256 `151A97C446D81C9D1F44BDCB93AFCC270B6271B0F3A1E4BBCDDBFBD77209B653`) records the checks; raw Logcat/private-log data was not retained. Build identities are in the evidence bundle.

## Interpretation and limits

This adds one release-derived WARN branch for a missing HID profile proxy to the wrapper's existing debug/test evidence. It does not verify the paired-device INFO route, other wrapper branches, real Bluetooth behavior, current/rotated file behavior or fallback for this call, physical API 35/OEM behavior, production R8 mapping/signing, or overall T122 completion. The wrapper-specific R8 keep seam and development signing prevent a production optimization/signature claim.

The temporary test and keep rule were removed, the exact candidate checkout returned clean, and the isolated diagnostic target/test packages were absent from both devices after the run. See the adjacent no-adapter WARN and invalid-address ERROR reports for those separate branches.
