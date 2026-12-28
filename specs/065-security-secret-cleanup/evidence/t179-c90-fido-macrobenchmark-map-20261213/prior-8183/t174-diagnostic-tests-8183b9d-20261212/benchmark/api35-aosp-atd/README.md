# T174 synthetic credential-list benchmark — API 35 ATD

Candidate: `8183b9d82ccbdf10c6b9038c3122b7ab11a9538c`  
Candidate tree: `67efb19350ce8e2a4756e737172fd591515b3507`  
Device: Android Test ATD / API 35 emulator (`emulator-5554`)  
Target: isolated `com.chimali.benchmark` package

## Result

The test failed: 1 test, 1 failure, 0 errors, 0 skips (57.734 s). `FrameTimingQuery` raised `IllegalStateException: Observed no expect/actual slices in trace`. No metrics were produced. The Gradle runner also failed to pull the failed iteration trace (`adb: cannot create ...: Not a directory`); afterward the trace path under `/sdcard/Android/media/com.chimali.macrobenchmark/additional_test_output` no longer existed, so no raw trace could be recovered. The retained `result.xml` and `benchmark-summary.txt` preserve the failure.

This is an API 35 benchmark instrumentation/trace-processing failure, not evidence of a credential-list performance regression. No inference is made from the API 29 result. The test used synthetic entries and the isolated benchmark package; that package was absent after the failed run.
