# Minified clipboard diagnostic preparation

Date: 2026-12-19
Base commit/tree: 6bc58586fa92ef65ca798495268f2421deab24a5 / eee83212ac76b1727cfa003a169216c8b679cfe0

## Evidence correction

The retained instrumentation-api35-transcript.txt is an additional earlier failure, before the target activity launched. Its metadata-only preflight timed out waiting for the observer result. It has no run-specific APK digest or clipboard-sharing record, so it is not attributed to the base candidate. Transcript SHA-256: 23c270ec457cf04c9461b974c12ea09d8ffaccb7e35084221ac1a59cdd98788d. The corrected failure-analysis-20261219.md SHA-256 is ba9a152ce5be35ab6dd8ea7728df6b7482fa81d9c17041735f29f37461a7e471. The two subsequent exact-APK runs remain failed and separately reported there.

## Diagnostic source change

On top of the base commit, the uncommitted disposable test activity now records a fixed failureStage label for service resolution, synthetic copy submission/result, metadata checks, cleanup-observer registration, or success receipt writing. The instrumentation assertion includes that label if publication fails. The labels contain no clipboard payload, exception message, ownership token, or other secret.

- app/src/clipboardAuditMinified/java/com/chimali/security/ClipboardTargetCopyActivity.kt SHA-256: 39217411d4d2c21ed49c1d9a22c8951d7c095a92ee1255dcae580404531e877e
- app/src/androidTestClipboardAuditMinified/kotlin/com/chimali/security/ClipboardTargetMinifiedLifecycleTest.kt SHA-256: e890ce2d7d0a28523932786a9a80fd2cf94afa05d41ca5a2aed5e2f95a54235a

This is a worktree-only diagnostic change, not a new committed candidate and not a passing runtime result.

## Commit and full local validation update

The diagnostic change above was committed as `292e19ddfda5c0b36a9d7d3b2dd252dc5ce3677e` (tree `e4efaacf4bb37bf25b087f4f171fac03a42fde6d`), with only the two listed fixture files in the commit. The repository pre-commit hook completed successfully, including Local CI, compile-all and host-test checks; no Android device workload ran. The commit message is `test(security): report minified clipboard failure stage`. The original test-only diagnostic remains separate from the earlier `6bc58586` security-policy candidate and its failed runtime attempts.

The diagnostic activity source hash is `39217411d4d2c21ed49c1d9a22c8951d7c095a92ee1255dcae580404531e877e`; the instrumentation test source hash is `e890ce2d7d0a28523932786a9a80fd2cf94afa05d41ca5a2aed5e2f95a54235a`. Runtime status remains unverified. AVD availability and the owner-controlled clipboard-sharing-off setting are still required, followed by an empty metadata-only preflight.

## Validation and blockers

Focused compile command: :app:compileClipboardAuditMinifiedAndroidTestKotlin with -PchimaliTestBuildType=clipboardAuditMinified, Gradle 9.6.0, cached JetBrains JDK 21.0.10, and the existing read-only dependency cache. Result: BUILD SUCCESSFUL, 173 tasks (7 executed, 166 up-to-date). No device test ran. The wider :app:tasks --all inventory command fails on existing Compose Preview task configuration when the debug variant disables unit tests; direct focused compilation succeeds.

At the device check, no ADB devices were available on ports 5037, 5038, or 5039, and the AVD was stopped. The emulator clipboard-sharing setting is not exposed in its config file or as a command-line option. Before recapture, the owner must turn off sharing in Extended Controls for this AVD. Then create a clean exact candidate, run metadata-only preflight, and proceed only if it reports absent; if it reports a clip, do not clear it unless ownership is established. Restore clipboard sharing after the run and record both states.
