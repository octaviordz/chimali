# Android GATT notification failure callback — configured output on API 29 and API 35 — 2026-11-24

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt`, SHA-256 `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3`.
- Temporary device-test source: `evidence/candidate-3b-t122-gatt-notification-callback-api29-api35-20261124/probe-source.kt`, SHA-256 `858320750f71e0b60dbfa32d55b2961a1ca15d7e34e92d9293d55c74cd9c8fe8`.
- Device-test APK SHA-256: `c48c52e51c6d8b27e9bb499962b6002a3f22152f8d015bf1f192c9a7b3899583`.
- Command: `:feature:fido2:connectedAndroidTest` filtered to `AndroidGattHostNotificationCallbackT122DeviceTest`, serial-scoped once per device.

## Probe and observations

The test initialized `Fido2Initializer`, supplied a mocked `BluetoothManager` and `BluetoothGattServer`, and completed both synthetic service registrations successfully through the captured callback. It then invoked `onNotificationSent()` with `BluetoothGatt.GATT_FAILURE` and a synthetic device address `SEC065_T122_GATT_NOTIFICATION_HOST_ADDRESS_20261124`. The candidate emitted the fixed warning `AndroidFidoBleGattServerHost: GATT notification callback failed`, forwarded the status to the supplied listener, and did not write the synthetic address to the configured private crash file.

The per-test process Logcat captures contained the fixed warning and no synthetic address. The full captures were scanned for that marker; only Fido2-tag lines are retained to avoid unrelated device logs. Full capture digests: API 29 `E292CB30DABD3D19CE92A9A77F36F2608E4EEBBCCBB9E2521D6C63A222DFB3F2`; API 35 `06892005151B68FABB5644AE7AB548723E3174EDB0F4A271F5DE67071901CEF9`.

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `a49484fe8debe39963392a80e5866382582e5ee3b7d262c6a5e56ab47a066048`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed; XML SHA-256 `6cc44e8a8960e5fc8674e2eb7b91998940f3ab51c071909c8e357d285b32502c`.

## Scope limits

This verifies only the synthetic non-success `onNotificationSent()` callback after mocked successful service registration. No real manager, GATT server, radio, host, or authenticator was used. Notification initiation (`notifyCharacteristicChanged`), other callback statuses, legacy pending-value paths, release routing, rotation/fallback, and OEM behavior remain UnVerified. T122 remains open.
