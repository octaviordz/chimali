# T122 prose scrubber diagnosticRelease probe — candidate 3b

- **Candidate production source:** frozen commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Probe source:** `app/src/androidTest/kotlin/com/chimali/security/T122ProseScrubberDiagnosticTest.kt`, SHA-256 `F3EB5F75EAC917778690F8FB78867EB6209085D228CB2899B380B2BAE36C2A85`. Test-only source outside the frozen candidate commit; the target app APK uses candidate 3b product sources. The helper reads only instrumentation-process Logcat records by PID.
- **Build:** non-debuggable, R8-minified `diagnosticRelease` target (`com.chimali.diagnosticrelease`) with development signing, and `diagnosticReleaseAndroidTest` (`com.chimali.diagnosticrelease.test`). Target APK SHA-256 `27B5847BA9DD4161283AD192BF8CD4155F6C06840AEDCF57AC0D01EB1773CAE0`; test APK SHA-256 `7B91AC5B29617D773CBA517C8EF18712CC211252E5EAC6F355B075FA16D9989B`. APK output metadata is retained in the bundle.
- **Command:** `:app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.T122ProseScrubberDiagnosticTest#proseSensitiveValuesAreRedactedInConfiguredReleaseFileAndOmittedFromLogcat -Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_PROSE_RELEASE_20261124 -Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_PROSE_RELEASE_20261124 -PchimaliTestBuildType=diagnosticRelease`.
- **Environment:** Windows, Gradle 9.6.0, JDK 25 launcher/JDK 21 daemon.

## Results

The test passed 1/1 with zero failures, errors or skips on both attached cohorts:

| Cohort | Device | Retained XML SHA-256 | Raw XML SHA-256 before device-label redaction |
| --- | --- | --- | --- |
| API 35 AOSP emulator | Android 15, x86_64 AOSP ATD | `DB3974B1EC50D3D5C955040E4F8DCF3A5353ED4C74BB2A2C683A7C324FF68CE6` | `A2E430C677DF8505EA4CE4621A39A1374097690BF0EB1D9CB6B5C2E865EA94EA` |
| Mi A2 | Android 10, API 29, Xiaomi | `1B51548355E74EFF5C0A76CA6E1966A4D4FF37397605A23D023029763C73D40C` | `6374B070F9D5E5213AD8AEDAEA80F5F52A18D1E41D6E5FB87090B0FE52FE4E40` |

The test logged synthetic prose password and seed values, each with suffix text. It verified that both values reached the configured app-private file in redacted form and that the marker and suffixes were absent. The captured instrumentation-process Logcat contained no run ID, confirming the release path omitted those diagnostics from Logcat. Sanitized excerpts normalize timestamps and PIDs; their SHA-256 hashes are `2A3821DBC01722B3F6CF67C314999B9971F1FE1E2AAF30031D7FA6E5E48C9058` (API 35) and `50654C428504608E4D52796D61266ED87F502F8B533623A51C9205ABAF9284A1` (API 29). The isolated target and test package paths were absent after the run on both devices.

## Limits

This covers only two prose-shaped inputs through the configured release writer. The target uses development signing, so this does not establish production signing or mapping identity. It does not cover release crash rotation/fallback/direct sinks, other emitters, OEM/native retention or iOS. The XML sanitization changes only the ADB serial to a cohort label; test names and outcomes are unchanged. This bounded probe does not complete T122.

Artifacts: `evidence/candidate-3b-t122-prose-scrubber-release-api29-api35-20261124/` contains sanitized test XML, normalized Logcat excerpts, the test source and both APK output-metadata files.
