# Android legacy GATT duplicate-pending notification — configured API 29 evidence — 2026-11-24

## Candidate and artifacts

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt`, SHA-256 `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3`.
- Temporary instrumentation source: `evidence/candidate-3b-t122-gatt-legacy-pending-api29-20261124/probe-source.kt`, SHA-256 `719f1f39cb6c1bb66ba52e0c1dcae50c23e5dc6151f9edb209aaa2582b650448`.
- Device-test APK SHA-256: `6b2f295bdeb4311872a5bb79395183e6c902313eb0e3e864f5b687e981305421`.
- Command: `:feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.transport.AndroidGattHostLegacyNotificationPendingT122DeviceTest'`.

## Procedure and result

On the physical Xiaomi Mi A2/Android 10/API 29, the test initialized the candidate's configured logger and mocked successful service registration and a successful first legacy notification initiation. A second notification using a different synthetic host address and payload was submitted while the first value remained pending. The candidate rejected the second initiation; the first payload remained in the characteristic and the mocked platform method was not called for the second host. After a successful notification callback for the first host, the retained characteristic value was cleared and the callback status reached the listener.

The configured private crash log and per-test process Logcat contained the fixed `AndroidFidoBleGattServerHost: Legacy GATT notification already pending` warning. Both synthetic addresses and both payload markers were absent. Result: 1/1 passed. XML SHA-256 `61a4cd44db2c894e23fcc29978df3ae6b32f2369cf2cb54c24220aef8d6cfbd0`; sanitized Logcat SHA-256 `344a2235da0bbf032010a77e34156e3b19b890bccbb8e3c65eda6c5be0e32165`.

## Limits

This is a synthetic API 29 legacy-path test using a mocked GATT server. It does not establish actual notification delivery, concurrent callbacks, missing-callback cleanup, other Android/OEM behavior, API 33+ routing, release destinations, rotation, or fallback. T122 remains open.
