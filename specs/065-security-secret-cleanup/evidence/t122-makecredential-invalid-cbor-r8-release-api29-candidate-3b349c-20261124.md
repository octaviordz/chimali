# MakeCredential invalid-CBOR diagnostic in R8 release-derived build — candidate 3b, API 29

## Scope

This probe exercised the candidate `Ctap2MakeCredentialHandler` invalid-CBOR failure in the non-debuggable, R8-minified and resource-shrunk `diagnosticRelease` app on a physical Xiaomi Mi A2 running Android 10/API 29. The target was development-signed and is not a production delivery package. The test initialized `Fido2Initializer`, called the handler through reflection, and supplied a malformed synthetic request with an appended marker.

Temporary test-only R8 keep rules preserved the initializer, handler, and direct reflection dependencies so the instrumentation test could reach the branch. The handler and those dependencies were not fully obfuscated in this run; the broader app target remained R8-minified. The exact rules and relevant mapping excerpt are retained in the bundle. This is evidence of configured release-writer behavior with that explicit test seam, not proof for production signing or production mappings.

## Result

`Ctap2MakeCredentialInvalidCborReleaseT122ProbeTest#invalidCborFailureUsesConfiguredReleaseWriterWithoutRequestBytes` passed 1/1. The handler returned CTAP status `0x12`; the Fido2Initializer-configured private crash writer contained the fixed message `MakeCredential failed with a FIDO2 error`; the synthetic request marker was absent. No raw private log or unsanitized device Logcat is retained; the JUnit result and test source retain the assertions.

## Candidate and build identity

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Handler source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- `diagnosticRelease` target APK SHA-256: `677b583607cb2d4ae9a4821e64da0e755a1576cebea94803a9885671ec5a5f61`.
- Instrumentation APK SHA-256: `2b5de02e911019be994fc6852cfbd0e7263cc08aeb4e6f31a5bfcdfd691e212a`.
- Target package: `com.chimali.diagnosticrelease`, non-debuggable; development signing.

## Reproduction

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.Ctap2MakeCredentialInvalidCborReleaseT122ProbeTest' --console=plain --no-daemon
```

JUnit XML, test source, temporary R8 rules, mapping excerpt, sanitized observations and device/build facts are retained in `evidence/candidate-3b-t122-makecredential-invalid-cbor-r8-release-api29-20261124/` and hashed in `evidence/index.md`.

## Limits

Only the invalid-CBOR failure branch was exercised. This does not cover other MakeCredential diagnostics, production signing/mappings, direct or fallback sinks, release rotation, process death, other OS/OEM cohorts, or real authenticator/Bluetooth operation. T122 remains open.
