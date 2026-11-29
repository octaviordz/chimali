# T122 crash-writer rotation and fallback on physical Moto — candidate 3b

## Candidate and setup

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Device: physical Motorola moto g stylus 5G (2022), Android 13 / API 33.
- Target: candidate `diagnosticRelease`, non-debuggable, R8-minified, development-signed. Instrumentation: `diagnosticReleaseAndroidTest`.
- No test-source patch or product-source change was made. The instrumentation source SHA-256 is the frozen-candidate value `7E4704C37E2173A861613F8FFBD1DE2D37C87CE803AAFDFC54F90E857F94BF67`.
- Target APK SHA-256: `E6D8283A7A002EB3FC892B25FCAAA03D6797783BB4EE8AD4D56784D26DD2DEEB`; instrumentation APK SHA-256: `0C1F97A033D323E0027737C079EE52EB940E98BFF82E19BAD186D4526BDC5886`.

## Invocation and result

The focused `ConfiguredFidoDiagnosticPrivacyTest#configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures` case passed **1/1**, with zero failures, errors or skips. Gradle completed successfully: 452 actionable tasks, 10 executed and 442 up-to-date.

The test directly constructs the candidate `LocalCrashReportingLogWriter` with a synthetic 64-byte rotation threshold and writes a marker-bearing record twice. It asserts that both the active and rotated files contain redacted content and fixed throwable wording, with the synthetic marker absent. It then makes the synthetic `logs` path a regular file, captures the writer's `System.err` fallback, and asserts the fixed fallback label appears without the marker, path, or exception detail. The test cleans up its synthetic directory in `finally`.

The focused invocation was:

```powershell
$env:ANDROID_SERIAL = '<physical Moto/API 33 device>'
./gradlew.bat :app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 '-Dorg.gradle.jvmargs=-Xmx2g' '-Pkotlin.compiler.execution.strategy=in-process' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest#configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures' '-Pandroid.testInstrumentationRunnerArguments.syntheticMarker=SEC065_SECRET_MOTO_ROTATION_FALLBACK_20261125' '-Pandroid.testInstrumentationRunnerArguments.syntheticRunId=SEC065_RUN_MOTO_ROTATION_FALLBACK_20261125' '-PchimaliTestBuildType=diagnosticRelease'
```

## Evidence

| Artifact | SHA-256 |
| --- | --- |
| Sanitized test XML `evidence/candidate-3b-t122-moto-crash-writer-rotation-fallback-api33-20261125/TEST-physical-moto-api33.xml` | `F260AFFAEF6E323901C65DFF06F3A764F754EC210819C75E81B1F3C5B3152951` |
| Candidate-equal test source | `7E4704C37E2173A861613F8FFBD1DE2D37C87CE803AAFDFC54F90E857F94BF67` |
| Successful Gradle transcript | `773D5F1D7128AF6E3CE6C74A1FAC3EEAC231D79368DD412186426ED52EBB54A2` |
| Target output metadata | `279C13B18F48CF051EDE538F7EF6D3350701AF368C9A152E2285108E4B8A929A` |
| Instrumentation output metadata | `E9061FAC67FA280F430FDA9E147182F9FF53766F784F4A853DD76CBACDC820E6` |
| Build and device identity | `evidence/candidate-3b-t122-moto-crash-writer-rotation-fallback-api33-20261125/build-identity.txt` |

The raw test XML contained the ADB serial; the retained XML replaces only that value with the device cohort label. APK binaries are identified by SHA-256 and are not included in the repository bundle.

## Limits

This adds one physical Moto/API 33 observation of the candidate writer's rotation and filesystem-fallback behavior. The writer was directly constructed by the instrumentation test; this does not prove the app's ordinary startup configuration or full production R8/signing behavior. It covers one synthetic record shape, one forced rotation threshold and one forced filesystem failure. It does not establish other emitters/destinations, live HID, iOS/native output, or independent semantic review. T122 remains open.
