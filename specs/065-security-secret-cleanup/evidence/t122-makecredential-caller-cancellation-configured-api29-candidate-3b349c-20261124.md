# MakeCredential caller cancellation on physical API 29 — 2026-11-24

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt`, SHA-256 `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- Test-only source: `candidate-3b-t122-makecredential-cancellation-api29-20261124/MakeCredentialCancellationT122DeviceTest.kt`. It dispatched a valid synthetic registration event, then cancelled the handler with a `CancellationException` carrying a marker.
- Device: physical Xiaomi Mi A2 / Android 10 / API 29; isolated package `com.chimali.t122mcapi29`. Command, APK hash, source, JUnit XML, device facts and sanitized output are retained in the bundle.
- Result: 1/1 passed. Cancellation propagated, the deferred completed as cancelled, event cleanup completed and the ceremony lock was released. The configured private writer retained only the prior algorithm-selection metadata; process Logcat showed request admission, algorithm selection and event-wait labels. No cancellation cause, request identity, registration-failure label or timeout label appeared in either output.
- Scope: synthetic caller cancellation only, one physical API 29 debug/test cohort. It does not verify Android process death, timeout (minimum configured timeout is 30 seconds), successful registration, release/R8, rotation/fallback, real authenticator/Bluetooth or other OEMs. T122 remains open.
