# T122 LatencyProfiler host output evidence — 2026-11-23

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/LatencyProfiler.kt`, SHA-256 `733d43ed13ed89579e820e73df23f5f95475660ed14568bf13f5e044c290be83`.
- Candidate test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/LatencyProfilerUserWindowTest.kt`, SHA-256 `da0f237e7bdcae0107f40b9554ab7dbc629e7684a236b8e893f92b1a688d1a72`.
- Exact-candidate run: full `:feature:fido2:testAndroidHostTest` on Windows, Gradle 9.6.0, JDK 25, documented in `fido-full-host-candidate-3b349c-20261122.md`.
- Retained XML: `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.performance.LatencyProfilerUserWindowTest.xml`, 4 tests, 0 failures/errors/skips, SHA-256 `0c3278aa58b644bc496e4f002d433900fcd86c0d4929e01248714359751c720d`.
- The test captures the direct Kermit writer in memory, exercises a fixed `LatencyOperation.GET_ASSERTION`, confirms the output contains the fixed `GetAssertion` label, and exercises the fixed unmatched-start warning. The declared marker is not passed to the profiler, so its absence is not evidence of marker redaction. The test does not observe Android Logcat or app-configured writer routing.
- Disposition: Host-only, limited for this source's fixed-label direct output. Actual Android destinations and the separate `AndroidLookupTraceEventSink` remain Unverified; T122 remains open.
