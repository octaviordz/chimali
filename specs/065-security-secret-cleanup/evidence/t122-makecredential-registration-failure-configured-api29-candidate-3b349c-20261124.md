# MakeCredential registration-failure diagnostics on physical API 29 — 2026-11-24

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt`, SHA-256 `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- Test-only source: `candidate-3b-t122-makecredential-registration-failure-api29-20261124/MakeCredentialRegistrationFailureT122DeviceTest.kt`. It encoded a synthetic valid CTAP MakeCredential request with ES256 and `credProtect=3`, observed the registration event, and completed it with a synthetic operation-denied outcome carrying a marker.
- Device: physical Xiaomi Mi A2 / Android 10 / API 29; isolated package `com.chimali.t122mcapi29`. Command and APK identity are retained in the bundle.
- Result: 1/1 passed. Handler returned CTAP operation-denied status `0x27`, released its ceremony lock, and the event bus reached the terminal failure state. Configured Logcat and private output contained algorithm selection `[-7]` / `ES256`, `credProtect policy=3`, and the fixed registration-failure label. Synthetic RP/user/display/credential and error-detail markers were absent from both destinations.
- The algorithm and policy are request-controlled protocol metadata, not credential secrets. Their diagnostic acceptability remains for independent policy review.
- Scope: one synthetic failure terminal on debug/test, one physical cohort. It does not cover successful registration/attestation, timeout/cancellation branches, release/R8, rotation/fallback, live authenticator/Bluetooth or other OEMs. T122 remains open.
