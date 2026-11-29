# T122 FIDO2 signing-failure diagnostic — API 29

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoService.kt`, SHA-256 `7a014fd1f8a72f44082ceb0fe518e2db8a28d4334fc11a2db8c91996e3019edf`; source matched the candidate at probe time.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, ADB serial `2ac6876`.
- Target APK: `diagnosticDebug`, isolated package `com.chimali.diagnosticdebug`, SHA-256 `A49805A6BBEE62FA89C86C169D017C711DC57B55E98A8D80BCDED4CC6BCE7E63`.
- Instrumentation APK SHA-256: `1857E94AC5F4F6A45B9977BC6DD79A63387EEFC6FD0C1DB436053C28A74B5DAA`.
- Probe source SHA-256: `0FF22ED3CA176652789B2C79E28B8D3A0E1A6382B80936E8636AA3D42D29AA80`.
- JUnit XML SHA-256: `29741BBA4D8972F763A87590648B20CD93DEADA0A4B88FBBEE0C4476E4B45A44`.

## Procedure and result

Built `:app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug`, then ran only `Fido2CryptoServiceSigningFailureT122ProbeTest` on the physical API 29 device. Build and instrumentation succeeded; 1/1 test passed.

The test injects a synthetic `GeneralSecurityException` whose message contains a unique marker from `HdkManager.deriveChildPrivateKey`, after returning a synthetic child factor for the P-256 signing flow. It also places the same marker in the synthetic signed-data bytes. The service returns `Outcome.Error` with the fixed message `Credential signing failed`; PID-scoped Logcat contains that fixed diagnostic and does not contain the exception/input marker. The test asserts that the operation-owned root seed, parent private key and child factor are zeroed.

The probe installs Kermit's `LogcatWriter` and Verbose threshold in the instrumentation process to capture this call; it does not invoke `Fido2Initializer` in the target application process. A sanitized fixed-message line is retained in `candidate-3b-t122-fido2-crypto-sign-failure-api29-20261124/sanitized-logcat.txt`.

## Scope and limits

This is a synthetic P-256 signing-operation failure, specifically child-private-key derivation failure before JCA `Signature.sign()`. It complements the earlier public-key derivation failure probe on API 29/API 35; it does not cover actual JCA/provider signing failures, EdDSA or ML-DSA signing failures, target-app process writer initialization, diagnosticRelease routing, private/rotated/fallback destinations, or additional OEMs. Those remain UnVerified and T122 remains open. Temporary instrumentation source and the diagnostic package were removed after the run; product source remained equal to the frozen candidate.
