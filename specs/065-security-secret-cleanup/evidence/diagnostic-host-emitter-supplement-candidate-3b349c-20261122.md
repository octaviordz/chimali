# Focused diagnostic host-test supplement — candidate 3b

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Checkout: clean detached worktree `feature065-candidate-3b349c`; Gradle 9.6.0; launcher JDK 25.0.5.1; Gradle daemon JDK 21.
- Scope: diagnostic emission, crash-log writer and rotation, privacy scrubber, performance sink, and startup permission warning host/unit assertions.

## Invocations

```powershell
.\gradlew.bat :feature:fido2:testAndroidHostTest --tests '*DiagnosticEmissionPrivacyTest' --tests '*LocalCrashReportingLogWriterTest' --tests '*PrivacyLogScrubberTest' --tests '*BaselineMeasurementsPrivacyTest' --console=plain --no-daemon --rerun-tasks
.\gradlew.bat :app:testDebugUnitTest --tests '*MainActivityPermissionDiagnosticTest' --console=plain --no-daemon --rerun-tasks
```

The app task resolved to `:app:testShrunkDebugUnitTest` in this build.

## Results

Both invocations passed: **30 tests across six reports; zero failures, errors, or skips**.

| Result XML | Tests | SHA-256 |
|---|---:|---|
| `candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.presentation.ui.DiagnosticEmissionPrivacyTest.xml` | 3 | `46ADB75C724F2D420F569ABA87E7E67C72F362E85D4E5A3F7550028D7DB0A832` |
| `candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T012WriteContract.xml` | 12 | `6FFDDC317A32B6FAE2A9ECE9FCD2A49F3AC14A9DE85142122C69F3FF59BD4EB5` |
| `candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T013LogBurstAndRotation.xml` | 4 | `8DED0F4441EFD45AE9362859E72B42BFFEC7B94C7F800C2E2390F1BE84AF18ED` |
| `candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.util.logging.PrivacyLogScrubberTest.xml` | 8 | `459CFAB731B2982994D4DA433C40DC528330EAE0A8B559006C120FC731B868C4` |
| `candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.fido2.util.performance.BaselineMeasurementsPrivacyTest.xml` | 1 | `B428D1E9259021181C0C21C7607024476D33F061A0248B3C397E5496152CE0E7` |
| `candidate-3b-diagnostic-host-results-20261122/TEST-com.chimali.MainActivityPermissionDiagnosticTest.xml` | 2 | `175230784033EEA78D415F712244666B444E52D3E4D00AA973C1348C22B167AA` |

## Limits

These assertions are host/unit evidence for the named sources. They do not establish every emitter's candidate runtime destination, all failure-path sinks, Android process-filtered Logcat behavior, iOS output, or overall T122 completion. T122 remains open.
