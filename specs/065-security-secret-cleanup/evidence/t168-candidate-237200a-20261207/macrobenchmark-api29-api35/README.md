# Candidate 237200aa credential-list macrobenchmark supplement

Bound to candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6` and capture `8910af3d-9b5a-425b-8361-8f276f6748b6`. This is supplemental evidence for `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`; it was collected after the independent review and does not change the canonical capture or the reviewer’s CSV.

Command: `\gradlew.bat :macrobenchmark:connectedBenchmarkAndroidTest --no-daemon` (run from repository root). The target was the isolated, release-derived, non-debuggable `com.chimali.benchmark` app; benchmark credentials are synthetic. The target uses the benchmark variant’s debug signing configuration and is not a production-signed artifact.

## API 29 Mi A2

`CredentialListScrollBenchmark.scrollCredentialList` passed 1/1 (0 failures/errors/skips) on the physical Mi A2/API 29. Five iterations produced `frameCount` `[214, 188, 154, 159, 155]` (median 159, min 154, max 214). `frameDurationCpuMs` percentiles: P50 9.257 ms, P90 21.068 ms, P95 25.857 ms, P99 245.230 ms. The five Perfetto traces, metrics JSON, Android test report, benchmark summary, and source/APK fingerprints are bound in `evidence-manifest.json`.

## API 35 ATD

The test failed 1/1 after 84.318 seconds with `IllegalStateException: Observed no expect/actual slices in trace`; no usable metrics were produced. During collection, adb also reported it could not create the trace-output destination (`Not a directory`). The overall Gradle task exited 1. API 29 results are not extrapolated to API 35.

Both isolated target/runner packages were absent from package lists after the run. The pre-existing `com.chimali` package was not targeted. There is no agreed performance pass/fail threshold, so the API 29 result establishes only that this synthetic scrolling benchmark ran and emitted metrics on one physical API 29 device. It does not establish production performance, security behavior, heap cleanup, or platform-wide rendering behavior.

The independent review response remains unchanged; request a reviewer addendum for this exact-candidate supplement before changing the row disposition. T168 remains open.
