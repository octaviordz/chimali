# T244 execution and candidate provenance

- Candidate commit: `f26bd683b16013a0422ab7e5f3fa9a56b03ce267`
- Candidate tree: `b0d5e09cf743e6ded3e528678730ae52a6cc0744`
- Parent: `c3116e95f388b7ce0d68b2e5bf601cec8b851841`
- Build: Gradle 9.6.0, Microsoft OpenJDK 25.0.5.1; offline, no daemon.
- Command: `:feature:vault:testDebugUnitTest --offline --no-daemon --rerun-tasks --console=plain --tests=com.chimali.feature.vault.ui.model.LabelUiModelPrivacyTest`
- Result: exit 0; 1 test passed, 0 failed, 0 errors, 0 skipped. The exact console log and JUnit XML are included.
- The test was rerun after commit creation. `verify_packet.py` compares the included source snapshots to the exact commit blobs and checks the report counts.
- Commit hook Local CI also completed successfully: Ktlint, Detekt, Release lint, merged-manifest security validation and 16 negative fixtures, compile, unit tests and KMP Android host tests. This is local CI evidence only; hosted integration remains Unverified.
- Build warnings: Java 25 restricted native-access warning, existing `shrunkDebug` debuggable/minified notice, Koin DSL deprecation, Compose icon/tab API deprecations, and unrelated existing test safe-call warnings. No build failure resulted.
- No Android device/emulator, UI navigation, Compose disposal, heap, provider/OS, production R8/signing or release workload was run for this row.

This review packet is bounded to the committed `LabelUiModel.toString()` redaction and its JVM test. The repository checkout contains unrelated uncommitted changes; the candidate commit contains exactly the two packeted files. Do not infer a clean-checkout run or apply unrelated working-tree changes to this candidate.
