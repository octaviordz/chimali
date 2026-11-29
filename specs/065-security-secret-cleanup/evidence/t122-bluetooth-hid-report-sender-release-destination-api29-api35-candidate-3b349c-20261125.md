# Bluetooth HID report sender release destination probe — 2026-11-25

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSender.kt`, SHA-256 `c649136713b365ca23a536f1e365143edf662b9cf691548551e01d98c680bfae`.
- Instrumentation: `candidate-3b-t122-hid-report-sender-release-destination-api29-api35-20261125/BluetoothHidReportSenderDiagnosticReleaseT122ProbeTest.kt`, SHA-256 `4c67826f64f4a4f791cd40d21ef7ff0ebe4ff7192977d5c8eded83f474d82847`.
- Command: `:app:connectedDiagnosticReleaseAndroidTest` with `chimaliTestBuildType=diagnosticRelease` and the exact probe class.
- The target asserted its application was non-debuggable, reflectively invoked the sender's null-profile branch with a synthetic marker byte array, then checked the app-private crash log and PID-filtered Logcat. It asserted the fixed WARN label was appended to the private file, the marker was absent there, and neither label nor marker appeared in the target process Logcat.
- Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `c482b4c8c706ff4ddb4776aec06f1e0d9bae83736a37f988771885457e0489c1`.
- AOSP emulator, Android 15/API 35: 1/1 passed; XML SHA-256 `9dbd92deca603e08bed104811dacc37084d2ce31f0f6a9694dc6a1d7b5ef3df3`.
- APK hashes, source hashes, device identity, and the R8 mapping excerpt are retained in the evidence bundle. The diagnostic target was R8-minified, resource-shrunk, non-debuggable, and development-signed. Temporary R8 keep rules preserved `BluetoothHidReportSender` for reflection and `Fido2Initializer`; those rules and the probe source were removed after the run. This does not establish the unmodified production R8 mapping, production signing, or production release behavior.
- Updated reviewer-matrix row 16 links this report. The retained structural audit passes with 56 rows, 215 evidence links, zero missing/malformed targets, and blank independent-review cells; output is in the evidence bundle.
- Scope: this is a synthetic null-profile branch and configured destination check only. It does not exercise live Bluetooth, the other four sender branches in release, rotation/fallback for this call, or all T122 emitters. The combined debug and release-derived probes improve row 16 coverage but do not close T122.
