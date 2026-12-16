# Test execution record

- Focused command: `./gradlew :feature:fido2:testAndroidHostTest --tests com.chimali.fido2.domain.model.PairedDeviceModelPrivacyTest --offline --no-daemon --rerun-tasks --console=plain`
- Result: successful; retained JUnit XML reports 1 test, 0 failures, 0 errors, 0 skipped.
- Report: `evidence/TEST-com.chimali.fido2.domain.model.PairedDeviceModelPrivacyTest.xml` (SHA-256 `45c3a978da211245c3f33766f6feafee10644ded881146e0b84b2b33e52757db`).
- The command was run from the shared implementation worktree. The source and test files were staged for the reviewed commit and their committed Git blob bytes match the included snapshots. This is not a clean-checkout test claim.
- The repository local commit hook passed Ktlint, Detekt, Release lint, debug/release manifest and security-policy checks, compile-all, and KMP Android host tests. The local hook explicitly states that hosted integration remains unverified.