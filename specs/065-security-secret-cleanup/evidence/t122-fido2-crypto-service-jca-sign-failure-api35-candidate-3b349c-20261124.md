# T122 Fido2CryptoService JCA signature failure diagnostic — API 35

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoService.kt`, SHA-256 `7a014fd1f8a72f44082ceb0fe518e2db8a28d4334fc11a2db8c91996e3019edf`; source matched the candidate at probe time.
- Device: Android Test Device AOSP emulator `dev35_aosp_atd_x86_64_Pixel_2`, Android 15 / API 35, ADB serial `emulator-5554`.
- Target APK: `diagnosticDebug`, isolated package `com.chimali.diagnosticdebug`, SHA-256 `A49805A6BBEE62FA89C86C169D017C711DC57B55E98A8D80BCDED4CC6BCE7E63`.
- Instrumentation APK SHA-256: `A3611A4961BE0B2A62309A871BC46AE2D2AC8A087576C3016FC876671F9710EA`.
- Probe source SHA-256: `3BA41C7EEA9B3457A5E6952AADC0965F0DFC6E5424F9C476EF15A84B77EC1959`.
- JUnit XML SHA-256: `3FCB4AB17C9B1A4C557BD434A0FF994190B273EB7AF8E5208480DDA45850047B`.

## Procedure and result

Ran only `Fido2CryptoServiceJcaFailureT122ProbeTest` from `:app:connectedDiagnosticDebugAndroidTest` on API 35. The build succeeded; 1/1 test passed.

The test installs a synthetic priority-1 JCA provider for `SHA256withECDSA`, invokes the candidate ES256 `Fido2CryptoService.sign` flow with synthetic input, and confirms the injected `SignatureSpi.engineSign()` is reached. The SPI throws a marker-bearing `SignatureException`. The service returns fixed `Outcome.Error` text `Credential signing failed`; PID-scoped Logcat contains this fixed message and omits the exception/input marker. Operation-owned seed, parent private key, child factor and derived private key are erased; the test removes the provider in `finally`. The sanitized output is retained in `candidate-3b-t122-fido2-crypto-jca-sign-failure-api35-20261124/sanitized-logcat.txt`.

As on API 29, the test installs Kermit's `LogcatWriter` in the instrumentation process; it does not invoke `Fido2Initializer` in the target application process.

## Scope and limits

This is synthetic ES256 `Signature.sign()` failure evidence on an AOSP API 35 emulator. Together with the API 29 run, it verifies two Android API cohorts for the same injected provider failure path. It does not cover genuine cryptographic providers or hardware keys, EdDSA/ML-DSA signing failures, target-app writer initialization, diagnosticRelease, private/rotated/fallback destinations, or additional OEM behavior. Those remain UnVerified and T122 remains open. Temporary instrumentation source and the diagnostic package were removed after the run; production source remained equal to the frozen candidate.
