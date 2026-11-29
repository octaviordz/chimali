# T122 Fido2CryptoService JCA signature failure diagnostic — API 29

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoService.kt`, SHA-256 `7a014fd1f8a72f44082ceb0fe518e2db8a28d4334fc11a2db8c91996e3019edf`; source matched the candidate at probe time.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, ADB serial `2ac6876`.
- Target APK: `diagnosticDebug`, isolated package `com.chimali.diagnosticdebug`, SHA-256 `A49805A6BBEE62FA89C86C169D017C711DC57B55E98A8D80BCDED4CC6BCE7E63`.
- Instrumentation APK SHA-256: `A3611A4961BE0B2A62309A871BC46AE2D2AC8A087576C3016FC876671F9710EA`.
- Probe source SHA-256: `3BA41C7EEA9B3457A5E6952AADC0965F0DFC6E5424F9C476EF15A84B77EC1959`.
- JUnit XML SHA-256: `1E7AE1DCC1F449AC7C9223234E153A76B4CE035CA7E2055688D58290A4126B93`.

## Procedure and result

Built `:app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug`, then ran only `Fido2CryptoServiceJcaFailureT122ProbeTest` on the physical API 29 device. Build and instrumentation succeeded; 1/1 test passed.

The test installs a synthetic JCA provider at priority 1 for `SHA256withECDSA`, drives `Fido2CryptoService.sign` with an ES256 descriptor and synthetic input, and verifies the injected `SignatureSpi.engineSign()` was reached. The SPI throws `SignatureException` with a unique synthetic marker. The service returns `Outcome.Error` with fixed message `Credential signing failed`; PID-scoped Logcat contains that message but not the provider-exception or signed-data marker. The test also confirms erasure of the operation-owned root seed, parent private key, child factor and derived child private key. The provider is removed in `finally`.

The test installs Kermit's `LogcatWriter` and Verbose threshold in the instrumentation process to capture this call; it does not invoke `Fido2Initializer` in the target application process. A sanitized fixed-message line is retained in `candidate-3b-t122-fido2-crypto-jca-sign-failure-api29-20261124/sanitized-logcat.txt`.

## Scope and limits

This is a synthetic ES256 JCA `Signature.sign()` provider failure on API 29. It complements the separate child-private-key derivation failure probe and the earlier public-key derivation failure evidence. It does not cover genuine Android cryptographic providers or hardware keys, EdDSA/ML-DSA signing failures, target-app process writer initialization, diagnosticRelease routing, private/rotated/fallback destinations, or additional OEMs. Those remain UnVerified and T122 remains open. Temporary instrumentation source and diagnostic package were removed after the run; product source remained equal to the frozen candidate.
