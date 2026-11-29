# BluetoothHidDeviceWrapper string-connect with no adapter on API 29 and API 35 — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`, candidate SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`.
- Exact-candidate instrumentation source: `evidence/candidate-3b-t122-bluetooth-wrapper-no-adapter-api29-api35-20261123/BluetoothHidDeviceWrapperAdapterMissingConfiguredT122DeviceTest.kt`, SHA-256 `bd8e98870200aebd1be402028975bca237e51659fd812d20a7fbfc5bf248fab6`.
- The test initializes configured writers through `Fido2Initializer`, injects a null adapter into the wrapper, calls the string-address `connect` overload with a synthetic marker, and verifies the call returns false. No system Bluetooth service is queried.
- Procedure: `ANDROID_SERIAL=<device> :feature:fido2:connectedAndroidTest` filtered to `BluetoothHidDeviceWrapperAdapterMissingConfiguredT122DeviceTest`, separately on each cohort.
- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed. Configured process Logcat contains the fixed `connect: BluetoothAdapter not available` warning and omits the synthetic address marker. XML SHA-256 `eaca1cf47c1459186b4ca643e8364a0d9a2567ac6764e91819c989ce31247ecb`.
- Android 15/API 35 AOSP emulator `emulator-5554`: 1/1 passed with the same Logcat result. XML SHA-256 `8ddeec492ce8ab3a135efc4125db20839afb5190baf10e483e50353c1417ca08`.
- Captured Logcat: API 29 `logcat-Mi-A2-API29.txt` SHA-256 `5ea18c826250ebed61f0f9bb7cde4d11d0f4234835ca9073623d43ee5d2ef881`; API 35 AVD `logcat-API35-AOSP-emulator.txt` SHA-256 `570f7d118bf3869d8c4de0ff63b3949cc4acf22ecd1106bc056559c8e2d03799`.
- Scope and limits: Covers only the no-adapter warning on these cohorts through configured debug/test Logcat. Warning-level private-file output is not claimed. Other wrapper branches, release routing, physical HID behavior and rotation/fallback remain UnVerified. T122 remains open.
