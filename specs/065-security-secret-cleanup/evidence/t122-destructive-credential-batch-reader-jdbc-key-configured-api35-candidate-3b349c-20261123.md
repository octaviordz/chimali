# Destructive credential batch JDBC and lookup-key Logcat probe — 2026-11-23

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt, SHA-256 1660784396bc9433b5e3a0f47d5f96fb164b10fe6cc521ebfe1262a14d15964b.
- API 35 AOSP instrumentation injected a synthetic JDBC SQLException and then MetadataLookupKeyUnavailableException from DAO flows. Both calls returned sanitized error outcomes. Their distinct fixed diagnostics appeared in process-filtered Logcat; the JDBC marker was absent.
- Result: 1/1 passed. This adds JDBC enumeration and missing metadata-key paths on debug/test Logcat. It does not establish invalid-row or hydration branches, release/private-file routing or physical/OEM behavior.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.DestructiveCredentialBatchReaderAdditionalBranchesT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation source was removed from the candidate after capture. Test source SHA-256 DA99F4E881D072513F929C7E504A97E4C8C2D79DD5E9059A778143380DE38ECF; JUnit XML SHA-256 DDA2BA6A3B0210E36BB379B5899A072864FDF92D095F33396A2E770480B5256C; sanitized Logcat excerpt SHA-256 13E1F4F8785213345B6578C007B6E27997F7F5A4DC0E748322ABCCA7F2104D07.
