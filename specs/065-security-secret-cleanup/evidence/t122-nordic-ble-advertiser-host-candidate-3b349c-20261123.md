# NordicBleAdvertiserController diagnostic — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt`, SHA-256 `ae699a169b7a474d3b3e111bff898f7127e7c140d8473d8f75cc9c3c0e3f4377`.
- Exercised test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserControllerTest.kt`, SHA-256 `57d9d7308d09ee57a15474f903a72d3bfb05dd1f65389f89cb9395141d75ef47`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.transport.NordicBleAdvertiserControllerTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 9/9 passed. The synthetic advertising exception test captured a nonempty fixed diagnostic, omitted the exception message/throwable, and confirmed the caller retained the original failure result.
- XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.transport.NordicBleAdvertiserControllerTest.xml`, SHA-256 `55d6d58c962b4228e7a9c2fe139de8262eea2a0d0aad12f65fd9b2c5d4e2f5cf`.
- Scope: host-only for advertiser startup failure. Actual Android BLE advertiser/runtime and configured diagnostic destination remain Unverified.
