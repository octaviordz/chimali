# MakeCredential default-timeout diagnostic in R8 release-derived build — candidate 3b, API 29

## Scope

This probe exercised the candidate `Ctap2MakeCredentialHandler` default 120-second timeout in a non-debuggable, R8-minified/resource-shrunk `diagnosticRelease` app on physical Xiaomi Mi A2/Android 10/API 29. A valid synthetic registration request was dispatched to the UI event bus and left unanswered, distinguishing handler timeout from caller cancellation. The target was development-signed and is not a production delivery build.

Temporary test-only keep rules preserved the initializer, handler, registration event/result types and direct reflection dependencies. Those classes are not fully obfuscated; the broader target remains R8-minified. Exact rules and the relevant mapping excerpt are retained in the evidence bundle.

## Result

`Ctap2MakeCredentialTimeoutReleaseT122ProbeTest#handlerDefaultTimeoutUsesConfiguredReleaseWriterAndCleansUp` passed 1/1 in 120.080 seconds. The handler returned CTAP status `0x2F`; the deferred registration event was cancelled, event cleanup completed, and the ceremony lock was released. The Fido2Initializer-configured private writer contained the fixed message `MakeCredential timed out after 120000ms`. Synthetic RP, user, display-name and credential markers were absent.

## Candidate and build identity

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Handler source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- `diagnosticRelease` target APK SHA-256: `1b1dee3862c0e8d7a017eb5fa630098e7b00783d05ac137ac359e060a0341376`.
- Instrumentation APK SHA-256: `53c4849d8e4a81077aed252a100ba660e0935baa77354eba1c1c82c190f6805f`.
- Target package: `com.chimali.diagnosticrelease`, non-debuggable; development signing.

## Reproduction

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.Ctap2MakeCredentialTimeoutReleaseT122ProbeTest' --console=plain --no-daemon
```

JUnit XML, test source, sanitized observations, temporary R8 rules, mapping excerpt and device/build facts are retained in the linked bundle and hashed in `evidence/index.md`.

## Limits

Only the default 120-second timeout is covered; the configurable 30-second minimum, production signing/mappings, other branches, direct/fallback failure, process death, release rotation, real authenticator/Bluetooth and other cohorts remain unverified. T122 remains open.
