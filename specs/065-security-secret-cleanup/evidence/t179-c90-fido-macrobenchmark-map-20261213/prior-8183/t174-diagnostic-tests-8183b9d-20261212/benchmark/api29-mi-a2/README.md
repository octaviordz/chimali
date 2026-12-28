# T174 synthetic credential-list benchmark — API 29 Mi A2

Candidate: `8183b9d82ccbdf10c6b9038c3122b7ab11a9538c`  
Candidate tree: `67efb19350ce8e2a4756e737172fd591515b3507`  
Device: physical Xiaomi Mi A2 (`2ac6876`), Android 10 / API 29  
Variant: isolated `com.chimali.benchmark`, release-derived, non-debuggable, locally debug-signed  
Test: `CredentialListScrollBenchmark#scrollCredentialList`

## Result

The exact worktree run completed successfully: 1 test, 0 failures, 0 errors, 0 skips; runtime 178.725 s. Five Perfetto iterations and the raw `benchmarkData.json` are retained in this directory. Frame count was 157–192 with median 172; `frameDurationCpuMs` P50 10.506 ms, P90 24.626 ms, P95 28.719 ms, P99 250.030 ms. The device reported that method tracing is disabled by default because it affects measurement on this ART version.

The benchmark creates 12 synthetic vault entries, uses them only for list scrolling, and clears only `com.chimali.benchmark` app data afterward. The target package was absent after the run. This is a one-device synthetic UI/performance observation only; it is not a pass/fail performance threshold, secret-retention/erasure result, product-variant validation, production-signing result, or cross-device claim.

`result.xml`, `benchmarkData.json`, the text summary, and five `*.perfetto-trace` files are the raw run artifacts. No credentials or real user data were used.
