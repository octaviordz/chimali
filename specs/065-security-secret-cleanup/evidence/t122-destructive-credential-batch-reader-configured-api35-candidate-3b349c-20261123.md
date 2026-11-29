# Destructive credential batch configured Logcat probe — 2026-11-23

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt, SHA-256 1660784396bc9433b5e3a0f47d5f96fb164b10fe6cc521ebfe1262a14d15964b.
- API 35 AOSP instrumentation initialized the candidate FIDO writers, injected a synthetic Android SQLite enumeration exception through the DAO, and confirmed an Outcome.Error. The fixed enumeration warning reached process-filtered Logcat; the exception marker was absent.
- Result: 1/1 passed. This covers only the Android SQLite enumeration-failure path on debug/test Logcat. Lookup-key unavailability, invalid records, hydration failures, release/private-file routing and physical/OEM destinations remain UnVerified.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.DestructiveCredentialBatchReaderConfiguredT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation source was removed from the candidate after capture. Test source SHA-256 8623B6FFC95DBB2EE278BE8F74B3EFFAD203B602813CB666E813ABFCBCD8C542; JUnit XML SHA-256 E537C1634E9C348356F1823B4473E68E2EB216FFCEEB4218A9C8F5B7C764E08D; sanitized Logcat excerpt SHA-256 B065EC950FA1C077954246A851EFFBD4B76F6A1DFA922A4C9F524875ACF5E4DE.
