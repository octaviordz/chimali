# T122 BaselineMeasurements rejected-send and open-window branches — candidate 3b

## Candidate and build

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt`, SHA-256 `50F7AB766B915C76EBEA8C08CD56205FA76F37F2056CEF68BD6D13B1AF0F0119`.
- Temporary probe source: `evidence/candidate-3b-t122-baseline-measurements-branches-api29-api35-20261125/probe-source.kt`, SHA-256 `87740B1F4C4F21EC2C3C9D9AFE27C90445A4D1EB673537109F32BF46D6FABAC6`.
- App/instrumentation package IDs: `com.chimali.diagnosticrelease` / `com.chimali.diagnosticrelease.test`.
- DiagnosticRelease app APK SHA-256: `33F9E1DF11E7F0FD6D6A233FC3FF0FF2204210DA55E853580876246387B4A6B3`; instrumentation APK SHA-256: `9D8E434A89BC6864DA71426B4713CC861B5071CB85D15CBE049AD3334CCE5602`.
- The target was non-debuggable, R8-minified and resource-shrunk, and used development signing plus `proguard-rules-diagnostic-probe.pro` (SHA-256 `A9C65913A980F263CEB835DA89563402C0DDBA85675BCBDC5A2C660D171D2721`). This does not establish production signing or the unmodified production R8 mapping.

## Result

`DirectFidoPerformanceLogcatBranchesPrivacyProbeTest#rejectedResponseAndOpenUserWindowEmitOnlyFixedOutcomeFields` passed 1/1 on the physical Xiaomi Mi A2 / Android 10 / API 29 and 1/1 on the AOSP Android 15 / API 35 emulator. The sanitized XML results and process-scoped output excerpts are retained in `evidence/candidate-3b-t122-baseline-measurements-branches-api29-api35-20261125/`.

The rejected-response case traversed `reportAccepted(..., accepted = false)` and observed the fixed `MakeCredential` label, `reports_accepted=false`, and `internal_budget=NOT_EVALUATED`. The open-user-window case called `startUserInteraction` without an end event, then reported an accepted response; output contained the fixed `GetAssertion` label, `user_window_open=true`, `internal_ns=unavailable`, and `internal_budget=NOT_EVALUATED`. In both cases, the probe asserted absence of raw, Base64, and hexadecimal forms of synthetic packet markers from the corresponding process-Logcat segment. The sanitized excerpts preserve the emitted diagnostic fields without timestamps or process IDs.

Command:

```powershell
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest --no-daemon --no-configuration-cache --console=plain '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.DirectFidoPerformanceLogcatBranchesPrivacyProbeTest'
```

Gradle removed the diagnostic app and instrumentation packages after the run. No permission prompt, wallet secret, or personal data was involved. The temporary probe source was archived and removed from the candidate worktree; production source and probe ProGuard rules were not changed.

## Scope and remaining gaps

This adds two branch observations for the direct `Log.println` sink, complementing the existing accepted-response and disconnect probe. It does not cover every `BaselineMeasurements` state, other direct or configured emitters, other destinations, production R8/signing, or real FIDO ceremonies. It is limited to two synthetic branches and two Android cohorts. T122 remains open for full per-emitter and destination reconciliation.
