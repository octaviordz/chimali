# Android GATT server unavailable — configured API 29/API 35 evidence — 2026-11-24

## Candidate and artifacts

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt`, SHA-256 `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3`.
- Temporary instrumentation source: `evidence/candidate-3b-t122-gatt-open-null-api29-api35-20261124/probe-source.kt`, SHA-256 `8d2fcbd8849d963034a0fa967e7a0d79132d2f345a6fd44b1735522ee6f74038`.
- Device-test APK SHA-256: `9ea84a594b2bc1784336945e16d56280c2b3b96fac9e057c32e53b78870441a4`.
- Command, run serially for each cohort: `:feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.AndroidGattHostOpenServerNullT122DeviceTest'`.

## Procedure and results

The test initialized the candidate's configured logger, returned a mocked `BluetoothManager` from the context, and made `openGattServer()` return null. On each platform the host returned an `IllegalStateException` with the platform startup detail to its caller. Configured private output and process Logcat contained only `AndroidFidoBleGattServerHost: GATT server startup failed`; the detail was absent from private output.

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed. XML SHA-256 `dbc5d792196a82d28e933136ecdf29a98729c528cecbb3daf1f22e5e44713111`; sanitized Logcat SHA-256 `84b6efd896408ad389da1ada084b854e12cf908f3844d0761f729f457121280a`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed. XML SHA-256 `a06ffc2ceb9717dcf42a3ef3a9d98cb38bdc5918e596010e462ca27aa9fd0a2c`; sanitized Logcat SHA-256 `3f15441fad157221239df6f64c8e6f6ec52d7cc46b3469eac4abb930ad463f29`.

The GATT manager was mocked; no production source changed. The temporary test source and detached worktree were removed after preserving the artifacts.

## Limits

This verifies only the null result from `openGattServer()`. It does not exercise a real adapter/GATT server, radio, peer, OEM behavior, release routing, rotation/fallback, or production signing. T122 remains open.
