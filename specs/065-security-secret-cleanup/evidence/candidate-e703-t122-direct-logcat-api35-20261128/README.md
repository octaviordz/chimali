# Candidate-e703 direct-Logcat probe — API 35

## Candidate and environment

- Candidate commit: `e70363d947cf8245d59dd750fe6294daf93f0a21`; tree: `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`.
- Candidate checkout: `D:\temp\chimali-sec065-candidate-70`; verified clean before/after build.
- Device: API 35 AOSP Android ATD x86_64 emulator `emulator-5554`.
- Gradle 9.6.0; build cache and provisioned JDK 21 under `D:\packages\gradle` (launcher process used installed JDK 25; Gradle daemon/toolchain JDK 21).
- Test inputs were synthetic packet markers generated in the instrumentation tests; no user credentials or clipboard data.

## Build and results

Built the app and instrumentation APKs from the exact clean candidate:

```powershell
.\gradlew.bat -g D:\packages\gradle -PchimaliTestBuildType=diagnosticDebug --no-configuration-cache --max-workers=1 :app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest
.\gradlew.bat -g D:\packages\gradle -PchimaliTestBuildType=diagnosticRelease --no-configuration-cache --max-workers=1 :app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest
```

Installed only isolated `com.chimali.diagnosticdebug` / `.test` and `com.chimali.diagnosticrelease` / `.test` APKs on the emulator, then ran the exact `DirectFidoPerformanceLogcatPrivacyTest` class in each. Both reported `OK (1 test)`. The debug probe observed the fixed MakeCredential operation/timing fields and disconnect reason while checking raw, Base64 and hexadecimal synthetic packet markers were absent. The non-debuggable diagnosticRelease probe verified `isDebug` false and suppression of direct MakeCredential timing and disconnect records, with the same synthetic-marker absence checks.

All four diagnostic package IDs were uninstalled after their respective run and `pm path` confirmed the target and test package absent. No normal `com.chimali` app package was installed, replaced or cleared.

### APK hashes

| APK | SHA-256 | Bytes |
|---|---|---:|
| `app/build/outputs/apk/diagnosticDebug/app-diagnosticDebug.apk` | `5f92386b1ff62d9e5af27b63dd6cedacc3b9e53c9f8a46f70d13e91146d3381b` | 125271142 |
| `app/build/outputs/apk/androidTest/diagnosticDebug/app-diagnosticDebug-androidTest.apk` | `c0690bf7726e093c405d6738c5195058ff6eb198eb46c0e45e53bd10c7c97853` | 4210955 |
| `app/build/outputs/apk/diagnosticRelease/app-diagnosticRelease.apk` | `00f26491133ea38958ca88fd4de1f9048992d7b00deea3e99f5a0c3e6ab2b014` | 62941500 |
| `app/build/outputs/apk/androidTest/diagnosticRelease/app-diagnosticRelease-androidTest.apk` | `6c6d521d32927d861f8e8f415fc91e6a15dfcf21d656be448eedf276a857122d` | 3119320 |

### Source hashes

| Source | SHA-256 |
|---|---|
| `app/src/androidTestDiagnosticDebug/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt` | `908ed1cf86fef7bc1d25be268d7d55c124626cf60ef0f49112dfb030aa17b31f` |
| `app/src/androidTestDiagnosticRelease/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt` | `56a11542acb7513b96f22c8baa65877c135d8fb50b382b3417c3d7d153917d0e` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt` | `9f56c17a105a83799f559909b90248981d87cc47a625a923343b1dd0f081f840` |

Build logs and instrumentation output are included in this folder. Their SHA-256 values are listed in `SHA256SUMS.txt`.

## Limits

The exact candidate `app/build.gradle.kts` (SHA-256 `d037873cf66de271c0be536a87ba7acd43b3d6622aa4bd9d4dfd82cfbd35155a`) assigns both `release` and `diagnosticRelease` to its `devRelease` signing configuration, which points to the standard user-home Android debug keystore. Thus these observations are definitively development-signed; no production-signing evidence was generated. The probe confirms only the direct `BaselineMeasurements` Logcat behavior on an API 35 AOSP emulator for this exact candidate. It does not establish production runtime destinations, physical/OEM behavior, other configured diagnostic writers, crash-file rotation/fallback, or the remaining T122 emitter and failure paths. T122 remains open and this evidence needs independent candidate-e703 review.