# T181 c90 macrobenchmark — 2026-12-13

Candidate c90dcff6 + uncommitted T181 test-only additions. Device: Xiaomi Mi A2, Android 10/API 29 (`xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`).

- Build: `:app:assembleBenchmark` + `:macrobenchmark:connectedBenchmarkAndroidTest` (self-instrumenting module; targetPackage `com.chimali.benchmark`). BUILD SUCCESSFUL in 3m28s.
- Result: **1/1 test passed**, five measured iterations of `scrollCredentialList`.
- Metrics: median frameCount 161.0; frameDurationCpuMs P50 10.31 / P90 24.3 / P95 28.054 / P99 247.354.
- Artifacts: `result.xml`, `com.chimali.macrobenchmark-benchmarkData.json`, five `*.perfetto-trace` files (iter000–iter004), `apk-sha256.txt`.
- Prior-candidate comparison: 8183b9d API 29 run passed with median 172 frames (see `t179-.../prior-8183/.../verify-benchmark.py`); API 35 ATD failure (`FrameTimingQuery`: no expect/actual slices) remains an execution limitation, not a product defect.

## Scope limits

Single device/API 29, debug-key benchmark variant, no pass threshold defined, synthetic fixture only. Does not prove renderer lifetime, heap retention, or production-signing behavior. Benchmark and target packages were removed by the harness (`pm list packages` shows neither `com.chimali.benchmark` nor `com.chimali.macrobenchmark` after the run).
