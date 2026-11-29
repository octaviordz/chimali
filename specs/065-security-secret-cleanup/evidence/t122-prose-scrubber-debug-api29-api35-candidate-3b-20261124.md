# T122 prose scrubber debug-output probe — candidate 3b

- **Candidate production source:** frozen commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Probe source:** `app/src/androidTest/kotlin/com/chimali/security/T122ProseScrubberDiagnosticTest.kt`, SHA-256 `A7EA09E5221539D9AF9B257C1E03D82E36ACC0B30CE6BCFD2935B7013739AFBC`. This is test-only code outside the frozen candidate commit; the target app sources remain candidate 3b. The Logcat helper was changed to filter by the instrumentation process PID before matching the synthetic run ID.
- **Build:** `diagnosticDebug` target (`com.chimali.diagnosticdebug`) and `diagnosticDebugAndroidTest` (`com.chimali.diagnosticdebug.test`). Target APK SHA-256 `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; test APK SHA-256 `86170DF8660F948557571FE047FA05DC8E6E375B6D7C2132F315A62AC3CB7B53`. APK output metadata is retained in the bundle.
- **Command:** `:app:connectedDiagnosticDebugAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.T122ProseScrubberDiagnosticTest#proseSensitiveValuesAreRedactedInConfiguredDebugFileAndLogcat -Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_PROSE_SYNTH_20261124 -Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_PROSE_SYNTH_20261124 -PchimaliTestBuildType=diagnosticDebug`.
- **Environment:** Windows, Gradle 9.6.0, JDK 25 launcher/JDK 21 daemon.

## Results

The focused test passed 1/1 with zero failures, errors or skips on both attached cohorts:

| Cohort | Device | Retained XML SHA-256 | Raw XML SHA-256 before device-label redaction |
| --- | --- | --- | --- |
| API 35 AOSP emulator | Android 15, x86_64 AOSP ATD | `8B88CF0838DB71C7B66E925C6D67742C6765684EAF7A014E4A8251B10030CA19` | `8B0AB63F39ADD06345984988D48A3E45468BF661832A358BD073D45E6B147C5E` |
| Mi A2 | Android 10, API 29, Xiaomi | `71E11DD160D9B4DCD8963D6AB53556132D8091CBF8DE56E6AB009C7A0D22200F` | `C33E7066DDE1008D2A5A00AC539036FB7FA72AE5F96B9FD77CF0A652DB6DAF5E` |

The test sent synthetic password and seed values with suffix text through Kermit. It asserted that the configured debug crash file and Logcat contained only `[REDACTED]` values, with suffixes and the synthetic marker absent. Retained PID-filtered Logcat excerpts show the fixed redacted lines; timestamps and process IDs were normalized, and the raw synthetic marker was absent. Their SHA-256 hashes are `FBB4F6F0ACDF302A2795E622E7F6BD20DB09ECE9EAEABC7AEA0AF7323375506E` (API 35) and `C0E13B405916870B8236C6173FFC0B10C5849891B10E1EB99884252845D83C40` (API 29). The target and test package paths were absent after the run on both devices.

## Limits

This is a debug configured-writer probe for two prose-shaped inputs. It does not establish diagnosticRelease/R8 behavior, crash rotation, fallback/direct sinks, other emitters, OEM Logcat retention or iOS/native output. The XML sanitization replaces only the ADB device serial with a cohort label; test names and outcomes are unchanged. This evidence adds a bounded probe and does not complete T122.

Artifacts: `evidence/candidate-3b-t122-prose-scrubber-api29-api35-20261124/` contains sanitized test XML, the test source and both APK output-metadata files.
