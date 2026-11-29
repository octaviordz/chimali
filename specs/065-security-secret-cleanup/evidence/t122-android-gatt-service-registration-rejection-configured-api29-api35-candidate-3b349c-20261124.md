# Android GATT service-registration rejection — configured API 29/API 35 evidence — 2026-11-24

## Candidate and artifacts

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt`, SHA-256 `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3`.
- Temporary instrumentation source: `evidence/candidate-3b-t122-gatt-registration-failure-api29-api35-20261124/probe-source.kt`, SHA-256 `e1849d3a648eacc870adf001b7a5d00ce0db2db13328d3a8e26fc806ac622efc`.
- Device-test APK SHA-256: `2da5ce7dd4f8bcf2d075930f5e3cc253edfd7064887e04def355008da1a9cc62`.
- Command, run serially for each cohort: `:feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.AndroidGattHostRegistrationFailureT122DeviceTest'`.

## Procedure and results

Two startup failure branches were exercised after opening a mocked GATT server:

1. `BluetoothGattServer.addService()` returned false.
2. `addService()` returned true, then its captured service-added callback supplied synthetic status `777`.

Both calls to `start()` returned failure. The caller retained the original service-registration details, but only the fixed `AndroidFidoBleGattServerHost: GATT server startup failed` diagnostic reached configured private output and process Logcat. The test confirmed the service UUID and synthetic numeric status were absent from private output; the per-test Logcat captures contained two fixed warnings and no UUID/status marker.

- Physical Xiaomi Mi A2, Android 10/API 29: 2/2 passed. XML SHA-256 `512ffef15fa61255c7cd8b4dcdc7565cea6bea6674a0b00d4922959d327b5a3dc`; sanitized Logcat SHA-256 `731dcd5b9af2cfede1b1a246a7d0dcafe0bc25940fcbabffd94044000b524210`.
- Android 15/API 35 AOSP ATD emulator: 2/2 passed. XML SHA-256 `8a475be89b6c89d2960eb4866cd9ebd9bfc3c126da621e5c3406b13dd0c94575`; sanitized Logcat SHA-256 `6c3f80cd1dc7d3481a62c3a7670f53fd518b907d73bc8f1eaf0a25c5b68d34da`.

The test uses mocked `BluetoothManager`/`BluetoothGattServer` calls and synthetic callback status. No production source was changed; the temporary test source and detached worktree were removed after retaining the probe and outputs.

## Limits

No real adapter, GATT service registration, radio, peer, or authenticator was used. This covers only `addService()` returning false and a non-success service-added callback. Registration timeout, thrown failures other than the separately probed permission exception, real Android stack behavior, OEM differences, release routing, rotation/fallback, and production signing remain unverified. T122 remains open.
