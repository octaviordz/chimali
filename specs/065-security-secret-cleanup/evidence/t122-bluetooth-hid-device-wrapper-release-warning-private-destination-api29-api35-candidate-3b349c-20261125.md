# Bluetooth HID device wrapper diagnosticRelease warning destination — candidate 3b

## Candidate and procedure

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`, SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`.
- Probe source: `candidate-3b-t122-wrapper-release-destination-api29-api35-20261125/BluetoothHidDeviceWrapperDiagnosticReleaseT122ProbeTest.kt`, SHA-256 `1ea7cc5c93fcdcf28e17fd84664cb22da728188280f52f6a388c3619a3483318`.
- Command: `:app:connectedDiagnosticReleaseAndroidTest -PchimaliTestBuildType=diagnosticRelease -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.BluetoothHidDeviceWrapperDiagnosticReleaseT122ProbeTest`.
- Target: non-debuggable, R8-minified/resource-shrunk `diagnosticRelease`, development-signed; not the production-signed APK.

The instrumentation constructed the exact candidate wrapper with a `ContextWrapper` returning `null` for `BLUETOOTH_SERVICE` and reflectively invoked `connect(String)` with a unique synthetic marker. The method returned `false` on the no-adapter branch. It did not query or change the Bluetooth adapter, profile, permission, pairing, or host state. Normal app startup configured the candidate FIDO2 log writers.

## Results

| Cohort | Result | Retained result |
|---|---|---|
| Physical Mi A2, Android 10/API 29 | 1/1 passed; no failures, errors, or skips | `candidate-3b-t122-wrapper-release-destination-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `dceebbe7d9d009886628ba6abfe23b2f7462d0dfc3a802543831b3135d95e5c2`) |
| AOSP ATD emulator, Android 15/API 35 | 1/1 passed; no failures, errors, or skips | `candidate-3b-t122-wrapper-release-destination-api29-api35-20261125/TEST-AOSP-API35.xml` (SHA-256 `954307c28ba7e6e03f724894ba9ef7e35deece5eef252c5aa72cffec184439ac`) |

The assertions verified that the fixed `connect: BluetoothAdapter not available` WARN was appended to `filesDir/logs/fido2_crash_log.txt`, the unique marker was absent from the appended file content, and both the warning and marker were absent from target-PID Logcat. `assertion-summary.txt` (SHA-256 `fa2bef12c401cab8776e4b81288aff4844e573fdfc653d480d62fe5450035b25`) records the passed checks; raw Logcat is not retained. `r8-mapping-excerpt.txt` (SHA-256 `5208f494b56f82874e7eb39340ec34c47e938593f2ddfecacb68c67ea42da2ce`) confirms the test target kept the wrapper's candidate name.

## Interpretation and limits

This adds one non-debuggable, release-derived WARN route for one no-adapter branch. A temporary R8 keep seam preserved the wrapper for reflection and was removed after the run; the R8 mapping and development signing therefore do not establish unmodified production optimization/signing. It does not cover other wrapper WARN/INFO/ERROR branches, current/rotated file behavior or fallback for this call, live HID behavior, physical API 35/OEM behavior, or overall T122 completion.

The temporary test source and keep seam were removed, diagnosticRelease target/test packages were absent from both devices after the run, and the frozen candidate worktree returned clean. See the source-to-destination map `t122-bluetooth-hid-device-wrapper-source-to-destination-trace-candidate-3b349c-20261125.md` and the older release-derived stale-unregister failure report for the distinct unhandled permission branch.
