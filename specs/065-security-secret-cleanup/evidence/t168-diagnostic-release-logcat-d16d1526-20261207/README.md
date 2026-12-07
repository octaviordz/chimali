# T168 diagnostic-release Logcat supplement — candidate `d16d1526`

## Purpose

This separate supplement records an exact-d16 diagnostic-release instrumentation run for the direct FIDO performance Logcat probe. It is intended for independent reassessment of:

- `U-APP-DIAG-DIRECT-SINK-TEST-001`
- `U-APP-DIAG-PROGUARD-PROBE-001`
- `U-APP-DIAGNOSTIC-RELEASE-VARIANT-001` (diagnostic-variant behavior only)

The original d16 packet and completed reviewer response are unchanged. This supplement does not assign new reviewer dispositions or establish release readiness.

## Run and result

- Candidate: `d16d1526bbbabce5454528f84f1b8f0891486e53`, tree `da06f9a54bc4324f91f1e1b666e79377bb2d4c39`.
- Capture context: canonical candidate run `3d40a43e-33b4-43fd-9bf4-a2c959488763`; trusted harness `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`.
- The execution checkout was `6205b6a22285b95c0d10db9459220765e525ba44`; its only candidate-to-checkout changes were under `specs/`. App, FIDO2, and benchmark sources matched d16.
- Command: `gradlew.bat -PchimaliTestBuildType=diagnosticRelease --project-prop android.testInstrumentationRunnerArguments.class=com.chimali.security.DirectFidoPerformanceLogcatPrivacyTest :app:connectedDiagnosticReleaseAndroidTest`.
- API 29 physical Xiaomi Mi A2: `1/1` passed, no failures/errors/skips.
- API 35 AOSP ATD: `1/1` passed, no failures/errors/skips.
- The test asserted the target was not debuggable and `isDebug` was false. It exercised synthetic packet values and checked that direct make-credential timing/packet diagnostics and disconnect diagnostics were absent from the target process Logcat segment.

The application APK was minified through `diagnosticRelease` R8; local R8 `mapping.txt`, `configuration.txt`, and `usage.txt` fingerprints are recorded in `evidence-manifest.json`. The rule and test source hashes bind to d16.

## Limits

`diagnosticRelease` uses the isolated `com.chimali.diagnosticrelease` package and the `devRelease` signing identity. This is not a production-signed `release` artifact and does not verify production signing or production R8 rules. It is limited to one physical API 29 device and one API 35 emulator, one direct sink test, synthetic data, and the named diagnostics. It does not address startup log order, every logging writer, hosted integration, or overall release readiness.

The two APKs and R8 outputs remain in the local Gradle build tree rather than this folder; their paths, sizes, and hashes are recorded and checked by the verifier when those build outputs are present. JUnit XML reports are copied here. No raw Logcat dump or synthetic marker value is retained.

## Reviewer request

Please reassess the three named rows using the exact-d16 sources, APK/R8 fingerprints, and reports. Accept only the narrow diagnostic-release direct-sink/keep-rule behavior supported by the test; keep production signing/R8 and other diagnostic writers unresolved unless supported separately. The original 348-row response remains unchanged until a separate reviewer addendum records a disposition.

Run `python verify-evidence.py` from this directory to validate the candidate identity, exact source hashes, copied reports, local APK/R8 fingerprints, and this folder’s SHA-256 manifest.
