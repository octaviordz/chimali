# Destructive credential invalid-row configured Logcat probe — 2026-11-23

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt, SHA-256 1660784396bc9433b5e3a0f47d5f96fb164b10fe6cc521ebfe1262a14d15964b.
- API 35 AOSP instrumentation supplied one malformed synthetic credential entity. The reader returned the fixed ValidationError, zeroed the synthetic RP and user text buffers, and emitted the fixed invalid-record diagnostic to process-filtered Logcat. Synthetic row markers were absent from process output.
- Result: 1/1 passed. This covers the invalid-record mapping path only. Hydration-time SQL failures, release/private-file routing and physical/OEM destinations remain UnVerified.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.DestructiveCredentialBatchReaderInvalidRowT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation source was removed from the candidate after capture. Test source SHA-256 B33FECE9C2C9FC42173B5A078B9719381CBF851A66A69767856F24433116CDFA; JUnit XML SHA-256 90B369E8E7FB688E63AC4AEED0CEC1FEAA6E285314917396FC63A23A3FD8D625; sanitized Logcat excerpt SHA-256 63B2D04FA84E0D699F65A16D9DB598E2E7FE7B9CFEC57D464444C0AD5F96A180.
