# CredentialListScreen biometric fallback diagnostic — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialListScreen.kt`, SHA-256 `2d495c79c04ca5dead70afcbced0178b8c93cc2d8fc03d187419c1514695475b`.
- Probe assertion source: `t122-probe-sources-candidate-3b349c-20261123/CredentialListScreenT122Probe.kt`, SHA-256 `fd57b94905e963ad38fdcb094cc5515bb7904d7f592c8d61a05a4d0240c5b4bf`.
- Command: `:feature:fido2:connectedAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.presentation.management.CredentialListScreenTest#biometricFallbackDiagnosticIsFixedAndOmitsCredentialMarkers --console=plain --no-daemon`, with `ANDROID_SERIAL=emulator-5554` (API 35 AOSP AVD; Gradle 9.6.0).
- Result: 1/1 passed. The instrumentation test opened the delete verification prompt and tapped “Use PIN instead”, requiring the fixed fallback diagnostic from a captured Kermit writer and verifying that the credential username and RP ID markers were absent.
- Retained XML: `candidate-3b-t122-device-api35-results-20261123/TEST-CredentialListScreenTest-biometricFallbackDiagnosticIsFixedAndOmitsCredentialMarkers.xml`, SHA-256 `a34c14d1a3c30d208cc21a1c18efd7a76bcbd93825434861021ff08006daf83b`.
- Retained device test log: `candidate-3b-t122-device-api35-results-20261123/logcat-CredentialListScreenTest-biometricFallbackDiagnosticIsFixedAndOmitsCredentialMarkers.txt`, SHA-256 `48f202df3885f4a45845e5adb339ffe58120f2c0547f9fb821e4d04e68129704`. This is the test-run transcript; the source assertion captures Kermit directly and does not claim that this test log is the configured app destination.
- Scope: API 35 AVD, limited to the fallback UI path and the in-memory Kermit writer. Other screen diagnostics, configured Android destinations, physical/OEM behavior and user-device output remain UnVerified. The temporary assertion was removed from the frozen candidate.

