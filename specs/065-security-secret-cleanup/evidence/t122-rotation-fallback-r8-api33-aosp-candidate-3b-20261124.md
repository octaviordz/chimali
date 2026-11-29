# T122 diagnosticRelease rotation/fallback probe — API 33 AOSP, candidate 3b

- **Candidate production source:** frozen commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Test-only source:** `ConfiguredFidoDiagnosticPrivacyTest.kt`, SHA-256 `C6E4AAB3B9C033F7133F60EB68F2F0B2FF8724E89018747A8B3A3F8866B8FCB2`; PID-filter helper patch SHA-256 `EFB776C50501C113888FCD0D2E69DD82101EFC63BCA8EDC77C5768E84E0B5065`. No production source or frozen candidate commit changed.
- **Device:** Android 13/API 33 AOSP ATD x86_64 emulator.
- **Build:** non-debuggable, R8-minified `diagnosticRelease` target (`com.chimali.diagnosticrelease`) with development signing; instrumentation package `com.chimali.diagnosticrelease.test`. Target APK SHA-256 `27B5847BA9DD4161283AD192BF8CD4155F6C06840AEDCF57AC0D01EB1773CAE0`; test APK SHA-256 `19342CE1D8B2F19DF7680E34C6E2E86E105ED13CDB71B651110B715EEA65B80E`. APK metadata is retained in the bundle.
- **Command:** `$env:ANDROID_SERIAL='emulator-5556'; .\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest#configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures -Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_ROTATE_API33_20261124 -Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_ROTATE_API33_20261124 -PchimaliTestBuildType=diagnosticRelease`.
- **Environment:** Windows, Gradle 9.6.0, JDK 25 launcher/JDK 21 daemon.

## Result

The focused case passed 1/1 with zero failures, errors or skips on API 33 AOSP. The test wrote two synthetic records through `LocalCrashReportingLogWriter` with a 64-byte limit, then asserted that both current and rotated files contained only the redacted value and fixed throwable wording, with the marker absent. It then forced an unavailable-log-directory fallback and asserted that `System.err` contained only the fixed fallback label, not the marker, private path or exception detail. Its temporary directory is deleted in `finally`.

The retained test XML SHA-256 is `8B129243B9464E674B5A1AB7735CCEC4982A2AB64C6529864632C5C2CC7105CA`; raw XML before the serial was replaced with the cohort label is `5EA11368E4DC4A8C3C720E8552BC85EF66895458980BDDAF4180A27B28DE65FC`. The normalized process Logcat excerpt SHA-256 is `5955077E9AF0F36A6D679CB8287F699EBBB2C15C6920A01A1BD53D235AD1FF52`; raw excerpt before timestamp/PID normalization is `1C7CFEB01C8BAA0514239B8E7C40691A8AA5D012500E19E84E63E558FA1D16A7`. The isolated target and test package paths were absent after the run.

## Limits

This adds Android 13/AOSP emulator evidence for the direct writer's current/rotated file and forced fallback paths. It does not establish Moto/OEM behavior, production signing/mapping, other emitters, direct framework sinks, full failure matrices, iOS/native output or independent semantic review. T122 remains open.

Artifacts: `evidence/candidate-3b-t122-rotation-fallback-r8-api33-aosp-20261124/` contains the sanitized test XML and Logcat excerpt, test source, PID-filter patch and APK output metadata.
