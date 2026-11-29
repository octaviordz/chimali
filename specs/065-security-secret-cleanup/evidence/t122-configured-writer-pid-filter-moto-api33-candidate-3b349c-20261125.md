# T122 configured-writer PID-scoped rerun on physical Moto — candidate 3b

## Candidate and setup

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Device: physical Motorola moto g stylus 5G (2022), Android 13 / API 33.
- Target: candidate `diagnosticRelease`, non-debuggable, R8-minified, development-signed. Instrumentation: `diagnosticReleaseAndroidTest`.
- The target APK SHA-256 is `E6D8283A7A002EB3FC892B25FCAAA03D6797783BB4EE8AD4D56784D26DD2DEEB`; instrumentation APK SHA-256 is `00CE049A48DD9FCDAC6ABF3281A8D33C35993010CC7CA358B388473098CE132E`.
- A test-only change scopes Logcat collection to the emitting process PID before matching the synthetic run ID. Patched test source SHA-256: `9205699A087F49A19DDE47798B407244A2254CF0B09C6BF984F831BFED3EC73E`; patch SHA-256: `EFB776C50501C113888FCD0D2E69DD82101EFC63BCA8EDC77C5768E84E0B5065`. The candidate instrumentation source was restored after the run; its SHA-256 is again `7E4704C37E2173A861613F8FFBD1DE2D37C87CE803AAFDFC54F90E857F94BF67`. No product source or frozen candidate commit changed.

## Invocation and result

The focused case `ConfiguredFidoDiagnosticPrivacyTest#configuredWritersRedactSyntheticValuesAndOmitThrowableDetails` passed **1/1**, with zero failures, errors or skips. Gradle completed successfully: 452 actionable tasks, 7 executed and 445 up-to-date. The exact successful console output and argument values are retained in the adjacent bundle.

The assertions require the non-debuggable target's FIDO startup record and redacted INFO/WARN records in app-private storage, fixed throwable wording, and absence of the synthetic marker from that file. The release branch also asserts the synthetic run ID and marker are absent from PID-filtered Logcat. The test exercises the configured writer path with synthetic inputs; it does not exercise live FIDO/Bluetooth behavior.

The focused invocation was:

```powershell
$env:ANDROID_SERIAL = 'ZY22G3FJSX'
./gradlew.bat :app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 '-Dorg.gradle.jvmargs=-Xmx2g' '-Pkotlin.compiler.execution.strategy=in-process' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest#configuredWritersRedactSyntheticValuesAndOmitThrowableDetails' '-Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_SYNTHETIC_MARKER_3B_PID_FILTER_MOTO_RERUN2_20261125' '-Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_CANDIDATE_3B_PID_FILTER_MOTO_RERUN2_20261125' '-Pandroid.testInstrumentationRunnerArguments.expectedDebug=false' '-PchimaliTestBuildType=diagnosticRelease'
```

The first default 4 GiB Gradle-heap attempt stopped during R8 before test execution because the JVM could not reserve native memory. The captured rerun above succeeded after reducing Gradle's heap and compiling Kotlin in-process.

## Evidence

| Artifact | SHA-256 |
| --- | --- |
| Sanitized test XML `evidence/candidate-3b-t122-configured-writer-pid-filter-moto-api33-20261125/TEST-physical-moto-api33.xml` | `D57C9ED763C6FA4E11338761A680A3247749CE47861FF30D020B5D0F729F1A8F` |
| Patched instrumentation source | `9205699A087F49A19DDE47798B407244A2254CF0B09C6BF984F831BFED3EC73E` |
| Test-only source patch | `EFB776C50501C113888FCD0D2E69DD82101EFC63BCA8EDC77C5768E84E0B5065` |
| Successful Gradle transcript | `247B198C202E7082B72C839415E2255C8E4B9C084F967D8FD271A2A0AADE0E05` |
| Target output metadata | `279C13B18F48CF051EDE538F7EF6D3350701AF368C9A152E2285108E4B8A929A` |
| Instrumentation output metadata | `E9061FAC67FA280F430FDA9E147182F9FF53766F784F4A853DD76CBACDC820E6` |
| Build and device identity | `evidence/candidate-3b-t122-configured-writer-pid-filter-moto-api33-20261125/build-identity.txt` |

The raw Gradle XML contained the ADB serial; the retained XML replaces only that value with the physical-device cohort label. Target and instrumentation APK binaries are identified by hashes and are not included in the repository evidence bundle.

## Disposition and limits

This successful physical API 33 run resolves the previous Moto-specific `Failed/UnVerified` result for this configured-writer assertion. The earlier failure is retained as historical evidence: its broad Logcat filter matched an `adbd` instrumentation command. The corrected test passed on the Moto with PID-scoped filtering, in addition to the API 29/API 33 AOSP/API 35 AOSP cohorts.

This is one configured-writer test path on one Moto device and a development-signed diagnostic build. It does not establish production signing or production R8 identity, every emitter or destination, rotation/fallback, OEM behavior beyond this assertion, live HID, iOS/native output, or independent semantic acceptance. T122 remains open.
