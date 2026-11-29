# U2F APDU additional routes on physical API 29 — 2026-11-24

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/U2fApduCommandHandler.kt`; candidate blob `d3d8d888c4927463d3b89e90fd4afca121f1cc68`, SHA-256 `b1398deb49827e5a57f6cce1f66d77b7cd0d3a552ce8d41725a0e22f24f95df7`.
- Test-only source: `candidate-3b-t122-u2f-additional-api29-20261124/U2fApduAdditionalRoutesT122DeviceTest.kt` (SHA-256 recorded in `artifact-sha256.txt`). It initializes `Fido2Initializer` and drives the exact candidate handler with synthetic, marker-bearing APDUs; no physical Bluetooth or remote peer is used.
- Command: `$env:ANDROID_SERIAL='2ac6876'; .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.U2fApduAdditionalRoutesT122DeviceTest' --console=plain --no-daemon`.
- Device: physical Xiaomi Mi A2, Android 10 / API 29; device facts are retained in the bundle.
- Result: 1/1 instrumentation test passed. The test exercised U2F_REGISTER, U2F_AUTHENTICATE, empty CTAP2-over-MSG, a successful CTAP2 dispatch, and malformed extended APDU data. It asserted four response enqueues, one CBOR dispatch, `CTAPHID_CBOR`, and transfer of only the one declared CBOR byte. Filtered process Logcat contains the fixed register/authenticate/routing/empty-data/malformed-length labels and no synthetic payload markers.
- Retained outputs: JUnit XML, sanitized Logcat, test source, device facts, build artifact identity and SHA-256 manifest in `candidate-3b-t122-u2f-additional-api29-20261124/`.
- Scope remains limited to this diagnosticDebug device-test harness and these branches. It does not prove release/R8 behavior, private-file output, real HID transport, rotated/fallback sinks, or other OEMs. The existing unknown-INS probe remains separately scoped. T122 remains open.
