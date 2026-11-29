# T122 configured-writer PID-filter rerun — API 33 AOSP, candidate 3b

- **Candidate production source:** frozen commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Test-only source:** `ConfiguredFidoDiagnosticPrivacyTest.kt`, SHA-256 `C6E4AAB3B9C033F7133F60EB68F2F0B2FF8724E89018747A8B3A3F8866B8FCB2`. Its Logcat helper was changed to filter by the instrumentation process PID before matching the synthetic run ID; patch SHA-256 `EFB776C50501C113888FCD0D2E69DD82101EFC63BCA8EDC77C5768E84E0B5065`. No production source or frozen candidate commit changed.
- **Device:** Android 13/API 33 AOSP ATD x86_64 emulator. This is an emulator cohort, not the previously used Moto G Stylus or an OEM physical device.
- **Build:** non-debuggable, R8-minified `diagnosticRelease` target (`com.chimali.diagnosticrelease`) with development signing; instrumentation package `com.chimali.diagnosticrelease.test`. Target APK SHA-256 `27B5847BA9DD4161283AD192BF8CD4155F6C06840AEDCF57AC0D01EB1773CAE0`; test APK SHA-256 `19342CE1D8B2F19DF7680E34C6E2E86E105ED13CDB71B651110B715EEA65B80E`. APK output metadata is retained in the bundle.
- **Command:** `$env:ANDROID_SERIAL='emulator-5556'; .\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest#configuredWritersRedactSyntheticValuesAndOmitThrowableDetails -Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_CONFIGURED_API33_20261124 -Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_CONFIGURED_API33_20261124 -Pandroid.testInstrumentationRunnerArguments.expectedDebug=false -PchimaliTestBuildType=diagnosticRelease`.
- **Environment:** Windows, Gradle 9.6.0, JDK 25 launcher/JDK 21 daemon.

## Result

The affected configured-writer case passed 1/1 with zero failures, errors or skips on API 33 AOSP. It asserted redaction in the configured private file, omission of throwable details, and absence of the synthetic marker/run ID from process-scoped Logcat. The retained Logcat excerpt contains only instrumentation runner and UI automation records. The isolated target and test package paths were absent after the run.

The rerun confirms the corrected PID-filtered harness on Android API 29, API 33 AOSP, and API 35 AOSP. It resolves the Android-version-specific test-harness ambiguity, but does not replace the Moto OEM rerun; the earlier Moto record remains Failed/UnVerified pending a corrected physical-device result. The API 33 AOSP observation makes no Moto or other OEM claim.

| Artifact | SHA-256 |
| --- | --- |
| Sanitized result XML `evidence/candidate-3b-t122-configured-writer-r8-api33-aosp-20261124/TEST-api33-aosp-atd.xml` | `80F84EAF50519B6CE51A2281DA731B2F7802ACEA637184A7F585C490F46C16FF` |
| Raw XML before device-label redaction | `D920EFCC2412802B5BCBC3CB3D3FACD63E0F0D4A044087B03FE8E8FEE76F493D` |
| Sanitized process Logcat excerpt | `41B9C95602C16D9EAC5A4C3F82B5526BDB0B63F387236EC0B9BD94B46B0338F9` |
| Raw process Logcat excerpt before timestamp/PID normalization | `55EFACE349C7B485E46BFFC69B47998A229F48F006E1C3ED03C3FBDD8F43AC04` |

The bundle also retains the test-only source, PID-filter patch and APK output-metadata files. XML sanitization replaces only the ADB serial with a cohort label; the Logcat excerpt normalizes timestamp and PID fields.

## Limits

This validates the configured writer and PID-filtered instrumentation on an AOSP API 33 emulator. It does not establish the Moto/OEM-specific result, production signing/mapping, other emitters/destinations, crash rotation/fallback/direct sinks, OEM Logcat retention, iOS/native output or independent semantic review. T122 remains open.
