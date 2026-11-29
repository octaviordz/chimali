# Bluetooth HID wrapper invalid-address ERROR destination — candidate 3b

## Candidate and procedure

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`, candidate-matched SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`.
- Probe source: `candidate-3b-t122-wrapper-invalid-address-release-api29-api35-20261125/BluetoothHidDeviceWrapperDiagnosticReleaseInvalidAddressT122Test.kt`, SHA-256 `C96F8232C9897D44596C0931A0CC88DC79C0C5E9EA5F23517B22CAE37A176F91`.
- Command: see `candidate-3b-t122-wrapper-invalid-address-release-api29-api35-20261125/command.txt`.
- The test passed a unique synthetic malformed address to the candidate `connect(String)` path. `BluetoothAdapter.getRemoteDevice()` rejected it with `IllegalArgumentException`; the wrapper returned `false` and emitted its fixed ERROR label. The probe did not pair or connect a device, change Bluetooth settings, or exercise the HID profile.
- Target: non-debuggable, R8-minified/resource-shrunk `diagnosticRelease`, development-signed; not the production-signed APK. A temporary keep rule preserved the wrapper for the test call and was removed after the run.

## Results

| Cohort | Result | Retained result |
|---|---|---|
| Physical Mi A2, Android 10/API 29 | 1/1 passed; no failures, errors, or skips | `candidate-3b-t122-wrapper-invalid-address-release-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `89DB7F097FCB0805AB61E918C5F435720E1BF3275BC9A7EDE08616E491751327`) |
| AOSP ATD emulator, Android 15/API 35 | 1/1 passed; no failures, errors, or skips | `candidate-3b-t122-wrapper-invalid-address-release-api29-api35-20261125/TEST-AOSP-API35.xml` (SHA-256 `10E032C6FB7FE6CC83DF68C79179441F0817951922291E4154B178A3CD0B74C2`) |

Assertions verified that `connect: invalid Bluetooth MAC address` reached `filesDir/logs/fido2_crash_log.txt`, while the synthetic address marker was absent. The fixed ERROR and marker were both absent from target-PID Logcat. `assertion-summary.txt` (SHA-256 `5764928DB28916A342D4E303FD87D627B7C0CE934A434F59CC6740B3923DC114`) records the checks; raw Logcat/private-log data was not retained. The R8 excerpt and build identities are in the evidence bundle.

## Interpretation and limits

This adds one release-derived ERROR branch for invalid address parsing to the wrapper's existing debug/test evidence. It does not verify paired-connect INFO, other wrapper ERROR branches, actual Bluetooth behavior, current/rotated file behavior or fallback for this call, physical API 35/OEM behavior, production R8 mapping/signing, or overall T122 completion. The wrapper-specific R8 keep seam and development signing prevent a production optimization/signature claim.

The temporary test and keep rule were removed, the exact candidate checkout returned clean, and the isolated diagnostic target/test packages were absent from both devices after the run. See the adjacent no-adapter WARN and paired-connect debug/test INFO reports for those separate branches.
