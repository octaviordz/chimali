# LatencyProfiler configured Logcat — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/LatencyProfiler.kt`, SHA-256 `733d43ed13ed89579e820e73df23f5f95475660ed14568bf13f5e044c290be83`.
- Temporary instrumentation source: `t122-probe-sources-candidate-3b349c-20261123/Fido2ConfiguredLatencyProfilerT122ProbeTest.kt`, SHA-256 `43738e2703a9e2978239debdc07cb287d51331f5a88440bb3c8386dd99067114`.
- Command: `:feature:fido2:connectedAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.Fido2ConfiguredLatencyProfilerT122ProbeTest --console=plain --no-daemon` with `ANDROID_SERIAL=emulator-5554` (Windows; Gradle 9.6.0; API 35 AOSP AVD).
- Result: 1/1 passed. The test initialized the candidate's configured writers, enabled verbose logging, exercised `LatencyProfiler.start/end` for the fixed `MakeCredential` operation, and found the fixed operation/timing label in process-filtered Android Logcat. The same label was absent from the pre-call Logcat snapshot. The profiler API receives no credential or RP values.
- Retained XML: `candidate-3b-t122-device-api35-results-20261123/TEST-Fido2ConfiguredLatencyProfilerT122ProbeTest.xml`, SHA-256 `b0c384067fa3cedd5d2c5f2c9d19a6005a587dec20e719e97cda2dbd17531f54`.
- Retained Logcat test transcript: `candidate-3b-t122-device-api35-results-20261123/logcat-Fido2ConfiguredLatencyProfilerT122ProbeTest.txt`, SHA-256 `f61cce3cc12db691f033b6d186fd53a5a03ce9b4824479647c6ed415f9683fe7`.
- Scope: API 35 AOSP debug/test Logcat only. Unmatched-start warnings, release routing, physical/OEM output and other destinations remain UnVerified. The temporary instrumentation source was removed from the candidate; the test package was absent afterward.
