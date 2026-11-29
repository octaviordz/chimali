# Android GATT notification initiation failure — configured API 29/API 35 evidence — 2026-11-24

## Candidate and artifacts

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt`, SHA-256 `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3`.
- Temporary instrumentation source: `evidence/candidate-3b-t122-gatt-notification-initiation-api29-api35-20261124/probe-source.kt`, SHA-256 `e93f2e1b48ca8b154d1f6f7365455e7a0ee6ee83ee117b6bb3d1b2c98a43ba6e`.
- Device-test APK SHA-256: `4fd0b8afc52d3a0664bac868032d268caa3b1f5d0d58bff8fdcfb2c6d7883c5`.
- Command, run serially for each cohort: `:feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.AndroidGattHostNotificationInitiationFailureT122DeviceTest'`.

## Procedure and results

The test initialized the candidate's configured FIDO logger, mocked `BluetoothManager.openGattServer()` and successful service registration, then called `AndroidFidoBleGattServerHost.notifyCharacteristicChanged()` with a synthetic host address and notification value. The mock returned `false` from the deprecated Boolean API on API 29 and `BluetoothStatusCodes.ERROR_UNKNOWN` from the newer status-code API on API 35. Both calls returned false. The API 29 legacy pending characteristic value was cleared after rejection. The configured private writer and process Logcat contained the branch's fixed warning; the synthetic address and value markers were absent from retained per-test output.

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed. XML SHA-256 `224a670a9679e03d53c1ecc121cd842fea9122b2ccb1bee1d7ee4478c7d696cc`; sanitized Logcat SHA-256 `5f72bfa53ffbc464afba4d89edfa5bdd26bd1fa6c8800887888afc56490702d8`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed. XML SHA-256 `0cf8561b16f5185ee72dc6c14f2da16cea5770d654e65fdac3c10af4eeffcfc7`; sanitized Logcat SHA-256 `ecc27982d0d3c156d08129902ec47c2ac57a2faa13cac51d8dd4d3f6f090feec`.

The harness uses a mocked GATT server, so it verifies the candidate's platform-version branch selection and failure handling, not Android radio delivery. No production source was changed; the temporary test source was removed with its detached worktree after artifacts were retained.

## Limits

No real GATT server, adapter, peer, authenticator, or notification delivery was used. This covers only a returned initiation rejection on API 29 and API 35. SecurityException/other thrown failures, additional Android 13–14 or OEM implementations, successful initiation and later delivery, other callback statuses, legacy duplicate-pending and missing-callback cleanup, release routing, rotation/fallback, and production signing remain unverified. T122 remains open.

