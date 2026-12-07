# Startup permission warning Logcat test — frozen candidate `b8859f87`

Date: 2026-12-02

## Bound identities

- Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Clean detached checkout was used at that commit/tree; no tracked source changes were present.
- Invocation: `:app:connectedShrunkDebugAndroidTest` filtered to `com.chimali.security.MainActivityPermissionDiagnosticInstrumentedTest` with `-Pandroid.testInstrumentationRunnerArguments.class=...`.
- Test source `app/src/androidTest/kotlin/com/chimali/security/MainActivityPermissionDiagnosticInstrumentedTest.kt` SHA-256: `624845a7c5933183aeb142d14662864a4928e63792f520f479463b584a3f95f9`.
- Target `shrunkDebug` APK SHA-256: `ea409f3d04704fa9f9cfb669aa55b1141a9851d1aa2d3f5f56653fd8db634ed0`.
- Instrumentation APK SHA-256: `94a6673e7a1a1eda81b1c3f745070be588c166752559d39db69169a0d8fe19dc`.

## Results

- Physical Xiaomi Mi A2 / Android 10 / API 29 (`2ac6876`): `deniedPermissionWarningOmitsSyntheticKeyFromLogcat`, 1 test, 0 failures, 0 errors, 0 skipped.
- Android 15 API 35 ATD x86_64 emulator (`emulator-5554`): same test, 1 test, 0 failures, 0 errors, 0 skipped.
- Both JUnit XML reports and the full Gradle console transcript are included. The two isolated `com.chimali.shrunk` packages were absent on both devices after the run.

## What the test establishes

The test creates a synthetic permission-name marker, calls the production warning formatter with that synthetic name marked denied, and writes start/end markers around the call. It reads only the current test process's bounded Logcat output and asserts that the fixed warning appears while the synthetic permission name does not. It does not access clipboard data, real permission state, credentials, or user content.

This provides candidate-bound execution evidence for `U-APP-STARTUP-PERMISSION-LOG-001` and `U-APP-STARTUP-PERMISSION-LOG-INSTRUMENTED-TEST-001`, subject to reviewer disposition. It does not establish production signing/R8 behavior, other devices, or broader logging/secret-erasure properties. Preserve the existing response CSV and Pending overall disposition; T168 remains open.
