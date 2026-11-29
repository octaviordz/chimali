# Android GATT host service-registration permission failure — configured output on API 29 and API 35 — 2026-11-24

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt`, SHA-256 `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3`.
- Temporary device-test source: `evidence/candidate-3b-t122-gatt-service-registration-api29-api35-20261124/probe-source.kt`, SHA-256 `36daf0855e6c4a690c72b71e7d8dda3b0fcce96df11ce786eb74c78e89befc7c`.
- Device-test APK SHA-256: `247a5776284c4e685e53811bad2794ac0ea6a34ed42d9ce014d4d9c8ce9205fd`.
- Command: `:feature:fido2:connectedAndroidTest` filtered to `AndroidGattHostServiceRegistrationT122DeviceTest`, serial-scoped once per device.

## Probe and observations

The test initialized `Fido2Initializer`, supplied a mocked `BluetoothManager` that returned a mocked `BluetoothGattServer`, and injected `SecurityException("SEC065_T122_GATT_SERVICE_REGISTRATION_PERMISSION_20261124")` from `BluetoothGattServer.addService()`. This reaches service registration after the candidate requests and receives a synthetic GATT server. The test verified that `start()` returns a failed `Result` with the original exception still available to the caller. The configured private log contained the fixed message `AndroidFidoBleGattServerHost: GATT server startup failed` and omitted the synthetic exception marker.

The per-test Logcat captures on both devices contained that fixed message and no marker. The full captures were scanned for the unique marker; only Fido2-tag lines are retained to avoid unrelated device logs. Full capture digests: API 29 `DFB677C3C13EA64BB6F0C30AE7D08A45426495C4496B3D3BE4C560E5251B349A`; API 35 `D4C2145A79A2B6EA2AC7480910EC856D16188A9A214D6312BBFEEC123ADC940B`.

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `8394b3bd6ee9b10e4ece33c4c75effbf1f1c95346e7431866d1a655066d5403c`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed; XML SHA-256 `e0647446e4370d42506ba80432bc207c7f83ca40b82ca2e49895b37588ae8622`.

## Scope limits

This covers the candidate's service-registration permission-failure catch and fixed startup diagnostic through the initialized private writer and Logcat on two Android cohorts. The manager/server were mocks; no adapter, actual GATT server, radio, peer, or authenticator was used. The original startup permission probe for failure before Bluetooth service access remains in `t122-android-gatt-host-startup-failure-configured-api29-api35-candidate-3b349c-20261123.md`. Registration rejection/status and timeout, asynchronous callbacks, notification, cleanup failure, release routing, rotation/fallback, and OEM behavior remain UnVerified. T122 remains open.
