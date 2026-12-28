# T181 clipboard minified API 35 capture

This supplement binds one successful foreground scheduled-cleanup test to Git commit `67d2e5a5715bb80428eff323efe4e35eacfb5057` (tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`) and the retained run output.

## Capture

- Gradle command: `./gradlew --no-daemon --console=plain -PchimaliTestBuildType=clipboardAuditMinified :app:connectedClipboardAuditMinifiedAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.ClipboardTargetMinifiedLifecycleTest`
- Result: `BUILD SUCCESSFUL`; one test, zero failures, errors, or skips; 37.717 seconds. JUnit timestamp: `2026-12-18T07:41:08`.
- Test: `ClipboardTargetMinifiedLifecycleTest#minifiedTargetPublishesSensitiveClipAndRecordsScheduledCleanupOutcome`.
- Device: physical ASUS AI2302, serial `[redacted-device]`, API 35, arm64-v8a.
- Run ID: `minified-70da6560-002f-4b22-8d8e-d6424c2d7a0b`.
- Toolchain: Gradle 9.6.0, AGP 9.5.1, Kotlin 2.3.21.
- Target APK SHA-256: `3758d3c07a186d4a665f0884a940a16082bad6d988cafaf994ce0f94fe85fd80`.
- Instrumentation APK SHA-256: `ddb1da480006f06db504f31cb2b0621529bb7a823667ccb6b6039891f4dba702`.

The retained observer log records an empty preflight, the synthetic marker observed after publication, and `absent` classifications at cleanup, post-cleanup, and final-cleanup checks. The log does not expose clipboard plaintext. The test assertions require sensitive metadata and ownership evidence. The evidence supports only the specific foreground scheduled-cleanup path under this minified audit test variant.

## Candidate/worktree qualification

The worktree was not clean at capture: `Fido2DatabaseCleanup.kt` had an unrelated tracked modification. `workspace-source-delta.patch` preserves that exact diff; reviewers should verify its digest and decide whether it could affect the built app or the candidate binding. Do not describe this as a clean-tree build or claim that the tested binary was produced solely from the commit. The commit patch is included for source inspection.

## Limits

This is one physical ASUS/API 35 run using a synthetic clip and the `clipboardAuditMinified` test/audit variant. It does not establish production signing or production R8 behavior, other OEM behavior, OS clipboard-history removal, process-death or force-stop cleanup, or overall T181/T168/T188/T189 closure. The test observer's `absent` result is an observation after the scheduled request, not proof of physical memory erasure.

