# MakeCredential busy-gate diagnostic in R8 release-derived build — candidate 3b, API 29

## Scope

This probe exercised the candidate `Ctap2MakeCredentialHandler` busy-gate terminal in a non-debuggable, R8-minified/resource-shrunk `diagnosticRelease` app on physical Xiaomi Mi A2/Android 10/API 29. The target was development-signed and is not a production delivery build. A synthetic prior `CeremonyLock` owner forced the gate to reject a request before parsing its bytes.

Temporary test-only keep rules preserved the initializer, handler and direct reflection dependencies so the test could invoke the candidate classes. Those classes are not fully obfuscated; the broader target remains R8-minified. Exact rules and the relevant mapping excerpt are in `evidence/candidate-3b-t122-makecredential-busy-gate-r8-release-api29-20261124/`.

## Result

`Ctap2MakeCredentialBusyGateReleaseT122ProbeTest#busyGateUsesConfiguredReleaseWriterWithoutRequestMarker` passed 1/1. The handler returned CTAP status `0x06`; the existing lock owner remained held until test cleanup. The Fido2Initializer-configured private writer contained the fixed busy warning, and the synthetic marker appended to the unparsed request was absent.

## Candidate and build identity

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Handler source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- `diagnosticRelease` target APK SHA-256: `677b583607cb2d4ae9a4821e64da0e755a1576cebea94803a9885671ec5a5f61`.
- Instrumentation APK SHA-256: `22116e65504bf929f9463433f58a91154730ba9945ce911493f56586c548ab62`.
- Target package: `com.chimali.diagnosticrelease`, non-debuggable; development signing.

## Reproduction

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.Ctap2MakeCredentialBusyGateReleaseT122ProbeTest' --console=plain --no-daemon
```

JUnit XML, test source, sanitized observations, temporary R8 rules, mapping excerpt and device/build facts are retained in the evidence bundle and hashed in `evidence/index.md`.

## Limits

One synthetic contention branch on one API 29 device was exercised. This does not establish real concurrent ceremony behavior, production signing/mappings, Bluetooth operation, additional OEMs, or every diagnostic destination. T122 remains open.
