# Bluetooth HID configuration diagnostic on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfigProvider.kt`, candidate SHA-256 `074c73cb958a5be7c3bfddf2f4b2a73c8912aa9d9706246b6057ba38c9fa4201`.
- Exact temporary probe source: `candidate-3b-t122-bluetooth-hid-config-physical-api29-api35-20261123/BluetoothHidConfigProviderConfiguredT122ProbeTest.kt`, SHA-256 `f958fc88ad41269dbe055781a51a69651e2a68df3c3aa05d052516eea7716116`. It resolved the production lazy configuration with Kermit configured to Logcat and asserted the fixed diagnostic reached the test process plus no manufacturer/model output.
- Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `2357df3e9d2435135eaa97422a5a3b8436ca1358c2da262b585a4d05c885f27b`.
- ASUS AI2302, Android 15/API 35: 1/1 passed; XML SHA-256 `5312b522aac33a7d7c718f0c44b4163ae123d153b4a121b1821f75bcfbda349a`.
- This covers one fixed configuration-resolution diagnostic through debug/test Kermit Logcat on two physical devices. Release routing and other T122 source/destination combinations remain UnVerified; no manufacturer/model values are logged by this source. T122 remains open.
