# T122 prose scrubber diagnosticRelease probe — API 33 AOSP, candidate 3b

- **Candidate production source:** frozen commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Probe source:** `T122ProseScrubberDiagnosticTest.kt`, SHA-256 `F3EB5F75EAC917778690F8FB78867EB6209085D228CB2899B380B2BAE36C2A85`. This is test-only code outside the frozen candidate commit; the target app APK uses candidate 3b product sources.
- **Device:** Android 13/API 33 AOSP ATD x86_64 emulator.
- **Build:** non-debuggable, R8-minified `diagnosticRelease` target (`com.chimali.diagnosticrelease`) with development signing; instrumentation package `com.chimali.diagnosticrelease.test`. Target APK SHA-256 `27B5847BA9DD4161283AD192BF8CD4155F6C06840AEDCF57AC0D01EB1773CAE0`; test APK SHA-256 `19342CE1D8B2F19DF7680E34C6E2E86E105ED13CDB71B651110B715EEA65B80E`. APK output metadata is retained in the bundle.
- **Command:** `$env:ANDROID_SERIAL='emulator-5556'; .\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.T122ProseScrubberDiagnosticTest#proseSensitiveValuesAreRedactedInConfiguredReleaseFileAndOmittedFromLogcat -Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_PROSE_RELEASE_API33_20261124 -Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_PROSE_RELEASE_API33_20261124 -PchimaliTestBuildType=diagnosticRelease`.
- **Environment:** Windows, Gradle 9.6.0, JDK 25 launcher/JDK 21 daemon.

## Result

The focused case passed 1/1 with zero failures, errors or skips on API 33 AOSP. Synthetic prose-shaped password and seed values with trailing text reached the configured private file in redacted form; the test asserted that the marker and suffixes were absent. The process-scoped Logcat check found no run ID, consistent with release diagnostics being omitted from Logcat. The target and test package paths were absent after the run.

The retained XML SHA-256 is `23FF9EA1059A9ECF002D2BCF2C3B10F768A0CDD8F4F2E941F3075DB0509B1769`; raw XML before device-label redaction is `F6FF3B4AFAA6A94FB7CEFF3AF6F9AFDCE5BFE9E597A09FAF78CCD3B6881C1206`. The normalized Logcat excerpt SHA-256 is `5ABDA690DE5E00D10631CA7B2648F2C470C2770770119B1C880FD345E02803B4`; raw excerpt before timestamp/PID normalization is `4C57ED47A1FCFC6615CB228C7EC6442E9923E8787140C1A52C1FAF6B499BC04B`.

## Limits

This adds one R8 release probe for two prose-shaped inputs on an AOSP emulator. Development signing does not establish production signing/mapping. It does not prove Moto/OEM behavior, other emitters/destinations, crash rotation/fallback, native/provider retention or iOS. T122 remains open.

Artifacts: `evidence/candidate-3b-t122-prose-scrubber-r8-api33-aosp-20261124/` contains the sanitized XML and Logcat excerpt, test source and APK output metadata.
