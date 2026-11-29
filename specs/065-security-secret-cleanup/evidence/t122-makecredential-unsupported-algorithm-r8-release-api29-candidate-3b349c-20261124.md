# MakeCredential unsupported-algorithm diagnostic in R8 release-derived build — candidate 3b, API 29

## Scope

This probe exercised the candidate `Ctap2MakeCredentialHandler` unsupported-algorithm failure in the non-debuggable, R8-minified and resource-shrunk `diagnosticRelease` app on a physical Xiaomi Mi A2 running Android 10/API 29. The target was development-signed and is not a production delivery package. The test initialized `Fido2Initializer`, called the handler through reflection, and supplied synthetic RP/user/credential identity markers with an unsupported COSE algorithm value.

Temporary test-only R8 keep rules preserved the initializer, handler, and direct reflection dependencies so the instrumentation test could reach the branch. As a result, the handler and those dependencies were not fully obfuscated; the broader app target remained R8-minified. The exact rules and mapping excerpt are recorded in `evidence/candidate-3b-t122-makecredential-invalid-cbor-r8-release-api29-20261124/`. This is evidence of configured release-writer behavior with that test seam, not proof for production signing or production mappings.

## Result

`Ctap2MakeCredentialUnsupportedAlgorithmReleaseT122ProbeTest#unsupportedAlgorithmFailureUsesConfiguredReleaseWriter` passed 1/1. The handler returned CTAP status `0x26`; the Fido2Initializer-configured private crash writer contained the fixed algorithm failure diagnostic and the request-supplied integer `123456789`. Synthetic RP, user, display-name and credential markers were absent. The algorithm is protocol metadata rather than a credential secret; its acceptability remains for independent policy review.

## Candidate and build identity

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Handler source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- `diagnosticRelease` target APK SHA-256: `677b583607cb2d4ae9a4821e64da0e755a1576cebea94803a9885671ec5a5f61`.
- Instrumentation APK SHA-256: `24dadcbf25b459205a23809502eb3e6bcb5bdda137a32de066eaa4a14a8c7082`.
- Target package: `com.chimali.diagnosticrelease`, non-debuggable; development signing.

## Reproduction

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.Ctap2MakeCredentialUnsupportedAlgorithmReleaseT122ProbeTest' --console=plain --no-daemon
```

JUnit XML, test source, sanitized observations and device/build facts are retained in `evidence/candidate-3b-t122-makecredential-unsupported-algorithm-r8-release-api29-20261124/`. The shared temporary keep rules and R8 mapping excerpt are in the adjacent invalid-CBOR R8 release bundle.

## Limits

Only the unsupported-algorithm failure branch was exercised. This does not cover other MakeCredential diagnostics, production signing/mappings, direct or fallback sinks, release rotation, process death, other OS/OEM cohorts, or real authenticator/Bluetooth operation. T122 remains open.
