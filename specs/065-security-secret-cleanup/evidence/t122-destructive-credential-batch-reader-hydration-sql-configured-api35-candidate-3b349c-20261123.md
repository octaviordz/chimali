# Destructive credential batch hydration SQL configured Logcat probe — 2026-11-23

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt, SHA-256 1660784396bc9433b5e3a0f47d5f96fb164b10fe6cc521ebfe1262a14d15964b.
- API 35 AOSP instrumentation supplied one valid synthetic credential row and injected a JDBC SQLException from public-key decoding during hydration. The reader returned a sanitized error, cleared the row's synthetic RP/user byte buffers, and emitted the fixed hydration warning in process-filtered Logcat without exception or row markers.
- Result: 1/1 passed. This covers the JDBC hydration SQL path only. Android SQLite hydration failures, release/private-file routing and physical/OEM destinations remain UnVerified.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.DestructiveCredentialBatchReaderHydrationT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation source was removed from the candidate after capture. Test source SHA-256 DAE49B0B083366571F2BB82C769CFABD0EF2E2B7A57B3A9ED6D13E4DEF0340D7; JUnit XML SHA-256 812E3BA6B3CA7A15C51BB4E0EF87B4B1D8B5593DC7DFCA20950D967D2D2F7E86; sanitized Logcat excerpt SHA-256 3B51F41F8D386B62725EAED2AA67BAFAAC8EE2E2DE54AADBD12683082845F1C6.
