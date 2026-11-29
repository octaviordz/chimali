# Android GATT cleanup permission failure — configured API 29/API 35 evidence — 2026-11-24

## Candidate and artifacts

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt`, SHA-256 `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3`.
- Temporary instrumentation source: `evidence/candidate-3b-t122-gatt-cleanup-permission-api29-api35-20261124/probe-source.kt`, SHA-256 `cec5d0e0b56e78448de66d38517c25184d805668eb043c32e8ca18767e9e81e7`.
- Device-test APK SHA-256: `f0bbc2adfe9b725b0d36f55e67e08beff6beddddc8abb3739fac11627265203c9`.
- Command, run serially for each cohort: `:feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.AndroidGattHostCleanupPermissionFailureT122DeviceTest'`.

## Procedure and results

The test initialized the configured FIDO logger and opened a mocked GATT server with successful synthetic service-registration callbacks. It then made `clearServices()` throw a `SecurityException` containing a synthetic marker and called `stop()`. On both cohorts, the configured private output and per-test process Logcat contained only the fixed `AndroidFidoBleGattServerHost: Permission lost during GATT cleanup` warning; the exception marker, host address and value marker were absent. On API 29, a legacy notification was first placed in the characteristic and no notification callback was delivered; despite the cleanup exception, the `finally` path cleared the retained characteristic value.

- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 passed. XML SHA-256 `c767291f030baa87edafd3ccb901193dea3db31a2770a581e799ec099dbc224e); sanitized Logcat SHA-256 `941d2970297e2d91d076f236c79dc7ecde169feecd96c5d2323b9806f74dab54`.
- Android 15/API 35 AOSP ATD emulator: 1/1 passed. XML SHA-256 `e391d55c07db90ccec91162c58d616c8c9d049564d85579f28e7c3d8943f29ea`; sanitized Logcat SHA-256 `a408b4dc1f24c8d9093b6521b3b61dae565aa3f42eaca5d43f6e8f8df1c41aca`.

The tests used mocked GATT services and a synthetic cleanup exception. No production source changed; the temporary test source and detached worktree were removed after preserving the outputs.

## Limits

No real Android GATT server, radio, peer, or authenticator was used. This covers the fixed cleanup warning and legacy-value release in the `finally` path after a synthetic permission failure. It does not establish real Android cleanup behavior, OEM differences, release routing, rotation/fallback, production signing, or other failure branches. T122 remains open.
