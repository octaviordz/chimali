# T121 changed-source review guide — candidate 69f73b2

Date: 2026-11-27  
Candidate: `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / tree `6a28c41d99581b7d54fb8af2eae30d193f449793`  
Comparison: candidate e4 `e4c64e947bc9d06740c30068d764570d536a2a39` to candidate 69.

This guide helps review the nine changed-source rows identified in the candidate-69 T121 worklist. It summarizes a static source diff only; it is not an independent disposition and does not replace candidate-bound testing or runtime evidence.

## Row-level source changes

| Usage ID | Source | Observed e4 → 69 change | Reviewer focus |
|---|---|---|---|
| `U-DIAG-CONFIGURED-FIDO-TEST-001` | `app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt` | Synthetic marker and run-ID generation was consolidated into `syntheticAuditValue`. The `expectedDebug` assertion changed from defaulting to `true` to running only when an instrumentation argument is supplied. | Verify the invocation supplies `expectedDebug` for each build variant whose debuggable flag is part of the claim. Recorded candidate test invocations do supply `expectedDebug=false`; a run without the argument no longer checks the flag. The host test source does not itself guarantee that all invocations pass it. |
| `U-FIDO-AUTH-NOTIFICATION-PRIVACY-DEVICE-TEST-001` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/Fido2AuthNotificationPrivacyDeviceTest.kt` | Failure message now lists remaining synthetic notification IDs/tags; the awaited removal assertion remains. | Diagnostic-only change; process-restart/SystemUI/OEM limits remain as stated in the worklist. |
| `U-FIDO-AUTH-PROMPT-TEST-OWNER-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreenTest.kt` | Removed explicit `setContentView(FrameLayout(...))` test cleanup. Semantics checks changed from exact-one assertions to presence checks for heading/live region; one lookup now uses merged semantics. | Determine whether activity/test teardown sufficiently releases Compose-held values; presence checks now permit duplicate headings/live regions. The test still erases its mutable text owners. |
| `U-FIDO-AUTH-SUCCESS-UI-001` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt` | Formatting-only change in the processing-state modifier. | No behavior change evident in this diff; verify exact candidate source hash and preserve runtime limitations. |
| `U-FIDO-CREDENTIAL-DISPLAY-NAME-TEST-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/CredentialDisplayNameTest.kt` | Removed explicit Compose-content disposal in `@After`. | Decide whether runner/activity destruction is sufficient for the terminal event that the worklist describes as composition teardown; no test-runner evidence is added by this source diff. |
| `U-FIDO-CREDENTIAL-LIST-UI-TEST-OWNER-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/management/CredentialListScreenTest.kt` | Removed a bounded `waitUntil` before the empty-state assertion; changed another bounded wait to `waitForIdle`. | Review asynchronous-state determinism and existing UI teardown; no direct secret cleanup behavior changed in the diff. |
| `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt` | Same formatting-only change as the authentication success row. | No behavior change evident; row remains dependent on the stated source-search result that no production constructor for `SelectingCredential` was found. |
| `U-FIDO-REGISTRATION-FLOW-UI-TEST-OWNER-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/integration/RegistrationFlowIntegrationTest.kt` | Removed explicit Compose-content disposal in `@After`; changed a synthetic credential ID fixture from a byte-array constructor to an encoded value. | Review whether activity/test teardown releases composition-held values. Fixture change appears test-only; verify decoded value remains a valid synthetic credential ID. |
| `U-FIDO-REGISTRATION-PROMPT-UI-TEST-OWNER-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/RegistrationPromptScreenTest.kt` | Removed explicit Compose-content disposal. Heading and live-region checks changed from exact-one assertions to presence checks. | Determine whether activity/test teardown is sufficient, and whether accepting duplicate headings/live regions is adequate for the claimed UI behavior. The test still erases its mutable text owners. |

## Diff scope and evidence limits

The nine worklist rows correspond to eight changed source paths because two usage rows map to `AuthenticationPromptScreen.kt`. The candidate-to-candidate diff reported 64 insertions and 72 deletions across those eight paths. Four test paths remove explicit composition-disposal calls; two accessibility tests relax exact-count assertions to presence; the configured diagnostic test makes the build-flag check conditional on an argument. These are reviewer questions, not automatic findings.

No tests were run for this guide. It does not claim the candidate-69 test suite was rerun, nor prove Compose framework release, renderer/heap cleanup, configured destination behavior, or production-signing behavior. Existing candidate-bound results and their limits remain in the other evidence packets.

