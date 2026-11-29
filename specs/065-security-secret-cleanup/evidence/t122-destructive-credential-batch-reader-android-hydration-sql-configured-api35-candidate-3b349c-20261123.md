# Destructive credential batch Android hydration SQL configured Logcat probe — 2026-11-23

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0; tree ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt, SHA-256 1660784396bc9433b5e3a0f47d5f96fb164b10fe6cc521ebfe1262a14d15964b.
- API 35 AOSP instrumentation supplied one valid synthetic credential row and injected android.database.SQLException from public-key decoding during hydration. The reader returned a sanitized error, cleared the synthetic RP/user byte buffers, and emitted the fixed hydration warning to process-filtered Logcat without exception or row markers.
- Result: 1/1 passed. This covers Android SQLite hydration failure only. Other Android API levels/OEM behavior and release/private-file destinations remain UnVerified.
- Exact invocation: ANDROID_SERIAL=emulator-5554 .\gradlew.bat :feature:fido2:connectedAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.DestructiveCredentialBatchReaderAndroidHydrationT122ProbeTest' --console=plain --no-daemon.
- Temporary instrumentation source was removed from the candidate after capture. Test source SHA-256 0DADA207D21A900DA76AC1FEAB5EFD1A58C14C829CB486F662CFADA800FB1BD9; JUnit XML SHA-256 08BC86B52365A5E8C46E042D01640056C492C610EAE6D6C7E195A808CCADE1F2; sanitized Logcat excerpt SHA-256 4BA66F8246C746CAD18A53DC7DC456974B4494207E77167FF0F30757F3DEB36D.
