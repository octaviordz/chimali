# T122 configured-writer PID-scoped rerun — candidate 3b

- **Candidate app source:** frozen commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Why this rerun:** the original configured-writer test searched the full Logcat buffer by run ID. On Moto/API 33, that matched the `adbd` instrumentation-command line and caused an inconclusive release Logcat assertion. This run changes only the instrumentation helper to request Logcat records for `android.os.Process.myPid()` before matching the run ID. The test-only diff is retained in `candidate-3b-t122-pid-filter-api29-api35-20261124/test-source-process-filter.patch` (SHA-256 `EFB776C50501C113888FCD0D2E69DD82101EFC63BCA8EDC77C5768E84E0B5065`).
- **Source identity:** the original candidate test-source Git-blob SHA-256 is `7e4704c37e2173a861613f8ffbd1de2d37c87ce803aafdfc54f90e857f94bf67`; the patched instrumentation source used for this run has SHA-256 `9205699A087F49A19DDE47798B407244A2254CF0B09C6BF984F831BFED3EC73E`. No production source or frozen candidate commit was changed.
- **Target and instrumentation APKs:** `diagnosticRelease` target package `com.chimali.diagnosticrelease`, SHA-256 `3A556F57621AEDEEBC6F8DAC402D4DB7F74AB3A87ECA3097FBC4BA80304A9017`; instrumentation package `com.chimali.diagnosticrelease.test`, SHA-256 `00CE049A48DD9FCDAC6ABF3281A8D33C35993010CC7CA358B388473098CE132E`. The target package uses candidate 3b application sources; only the test APK contains the PID-scoped harness change. Both output metadata files are retained alongside the test results.
- **Command:** `:app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest#configuredWritersRedactSyntheticValuesAndOmitThrowableDetails -Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_SYNTHETIC_MARKER_3B_PID_FILTER_20261124 -Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_CANDIDATE_3B_PID_FILTER_20261124 -Pandroid.testInstrumentationRunnerArguments.expectedDebug=false -PchimaliTestBuildType=diagnosticRelease`.
- **Build environment:** Windows, Gradle 9.6.0, JDK 25.0.5.1 launcher and compatible JDK 21 daemon. Gradle completed successfully after executing 452 tasks.

## Results

The focused case passed 1/1 with zero failures, errors or skips on both attached cohorts:

| Cohort | Device facts | Retained XML SHA-256 | Raw Gradle XML SHA-256 before device-label redaction |
| --- | --- | --- | --- |
| API 35 AOSP emulator | Android 15, API 35, x86_64 AOSP ATD | `87FDFF6C9A7EA8507EF0F7F6F2783D69E00C15E075B438288178BC2B9DD5C5B6` | `EFE716DEA01DC6AE6C2EC5BC835C87AB873A192D9B92878D2A99AA246AEECC11` |
| Mi A2 | Android 10, API 29, Xiaomi | `2E789776389DB3FA83DF6D56CCC1401939870186A74EFB0487372411B5A2E29F` | `498ECF879D2208650979DDC5B117D5BC48ACD669FA76C493C7FAE123873E6A4B` |

The test exercised the candidate-configured private writer with synthetic values and asserted redacted output and omitted throwable details. Its release branch also asserted that the run ID and synthetic marker were absent from process-scoped Logcat. The retained XML changes only the device property from the ADB serial to the cohort label; test names, counts and outcomes are unchanged. The target and test packages had no installed APK path after the run.

## Limits

This confirms the corrected harness on API 29 and API 35 only. It does not rerun the Moto/API 33 cohort, so the earlier Moto result remains Failed/UnVerified for that cohort. The new filter patch is ready for an API 33 rerun. This probe covers one configured-writer case; it does not close other per-emitter/destination gaps, iOS output or the independent semantic review. T122 remains open and unchecked.
