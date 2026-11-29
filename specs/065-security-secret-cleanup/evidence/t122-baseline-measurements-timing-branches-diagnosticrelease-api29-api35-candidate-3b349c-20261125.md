# T122 BaselineMeasurements timing-classification branches — candidate 3b

## Candidate and build

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt`, SHA-256 `50F7AB766B915C76EBEA8C08CD56205FA76F37F2056CEF68BD6D13B1AF0F0119`.
- Temporary probe source: `evidence/candidate-3b-t122-baseline-measurements-timing-branches-api29-api35-20261125/probe-source.kt`, SHA-256 `EF72B83978E12D8A8A7997EA37A7B587A4829AB355CAB71D15460CF0A0395966`.
- App/instrumentation package IDs: `com.chimali.diagnosticrelease` / `com.chimali.diagnosticrelease.test`.
- DiagnosticRelease app APK SHA-256: `33F9E1DF11E7F0FD6D6A233FC3FF0FF2204210DA55E853580876246387B4A6B3`; instrumentation APK SHA-256: `C9A2DA605C16D1D53B494D1677BCFBF5BB3A0B9B7BBDAF9C284F171CC6F98B67`.
- The target was non-debuggable, R8-minified and resource-shrunk, and used development signing plus `proguard-rules-diagnostic-probe.pro` (SHA-256 `A9C65913A980F263CEB835DA89563402C0DDBA85675BCBDC5A2C660D171D2721`). This does not establish production signing or the unmodified production R8 mapping.

## Result

`DirectFidoPerformanceTimingBranchesPrivacyProbeTest#timingClassificationsEmitOnlyFixedFieldsAndSyntheticMarkerStaysAbsent` passed 1/1 on the physical Xiaomi Mi A2 / Android 10 / API 29 and 1/1 on the AOSP Android 15 / API 35 emulator. Sanitized XML and process-scoped output excerpts are retained in `evidence/candidate-3b-t122-baseline-measurements-timing-branches-api29-api35-20261125/`.

The over-budget case delayed synthetic processing by 240 ms and observed the fixed `MakeCredential` label with `internal_budget=OVER_BUDGET` and `reports_accepted=true`. The inconsistent-interval case ended a synthetic user-interaction interval after `processingComplete`, making the measured user time exceed the processing interval; output reported `internal_ns=unavailable`, `internal_budget=NOT_EVALUATED`, and `user_window_open=false`. Both cases asserted that raw, Base64, and hexadecimal forms of synthetic packet markers were absent from their corresponding output segments. Sanitized excerpts omit timestamps and process IDs.

Command:

```powershell
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest --no-daemon --no-configuration-cache --console=plain '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.DirectFidoPerformanceTimingBranchesPrivacyProbeTest'
```

Gradle removed the diagnostic app and instrumentation packages after the run. No permission prompt, wallet secret, or personal data was involved. The temporary probe source was archived and removed from the candidate worktree; product source and probe ProGuard rules were not changed.

## Scope and remaining gaps

This adds two timing-classification observations for the direct `Log.println` sink. Alongside the existing accepted-response/disconnect and rejected-response/open-window probes, it covers the sampled output classifications `PASS`, `NOT_EVALUATED`, and `OVER_BUDGET`. It does not cover every `BaselineMeasurements` state, every direct/configured emitter or destination, production R8/signing, or real FIDO ceremonies. T122 remains open for full per-emitter and destination reconciliation.
