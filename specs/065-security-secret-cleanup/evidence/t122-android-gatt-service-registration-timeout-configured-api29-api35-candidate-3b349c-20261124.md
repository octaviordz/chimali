# Android GATT service-registration timeout — configured API 29/API 35 evidence — 2026-11-24

## Candidate and artifacts

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt`, SHA-256 `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3`.
- Temporary instrumentation source: `evidence/candidate-3b-t122-gatt-registration-timeout-api29-api35-20261124/probe-source.kt`, SHA-256 `5c210b87a2ec9d0958282493a42cd9446023923a8778906832aea390fec0a011`.
- Device-test APK SHA-256: `b3fdfa95b2ddff0288ec7fa33e22304ebd4605cdfe5821f827f0f5de1fa7da93`.
- Command, run serially for each cohort: `:feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.AndroidGattHostServiceRegistrationTimeoutT122DeviceTest'`.

## Procedure and results

The test initialized the configured FIDO logger, opened a mocked `BluetoothGattServer`, and made `addService()` return true without invoking the captured service-added callback. After the candidate's five-second registration deadline, `start()` returned a `TimeoutException` containing the service-registration context to its caller. Only the fixed `AndroidFidoBleGattServerHost: GATT server startup failed` diagnostic reached configured private output and process Logcat; the exception detail and service UUID were absent from private output.

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed. XML SHA-256 `74c0560aed796496f09152c560208fc08a33d4cafe1d0d0c60f9bfb42071bb49`; sanitized Logcat SHA-256 `730a00b71cb2547c847114a233b9b4d76a42f57937800fe33024589b1ab60322`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed. XML SHA-256 `b321f08158f67fd953288b39bc77b13ca0ffee81724d007ab6c72346aee2e957`; sanitized Logcat SHA-256 `a405c4f1ea3bd62a9db880c2dd4fc2f060c87d8eda5fa13361700eab6b0549a2`.

This test used a mocked GATT server. No production source changed; the temporary test source and detached worktree were removed after retaining the probe and output artifacts.

## Limits

No real Android GATT server, radio, peer, or authenticator was used. This verifies only the missing service-added callback timeout. Real-stack timing, other failure statuses, OEM behavior, release routing, rotation/fallback, and production signing remain unverified. T122 remains open.
