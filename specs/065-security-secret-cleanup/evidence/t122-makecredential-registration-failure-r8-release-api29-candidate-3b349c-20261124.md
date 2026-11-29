# MakeCredential registration failure diagnostics in R8 release-derived build — candidate 3b, API 29

## Scope

This probe exercised the candidate `Ctap2MakeCredentialHandler` registration failure after supported-algorithm selection, credential-protection policy parsing, UI-event dispatch and a synthetic `OperationDenied` result. It ran on a physical Xiaomi Mi A2/Android 10/API 29 against a non-debuggable, R8-minified and resource-shrunk `diagnosticRelease` app. The target was development-signed and is not a production delivery package.

Temporary test-only R8 keep rules preserved the initializer, handler, event/result types and direct reflection dependencies so the test could invoke the target handler. Consequently, these classes were not fully obfuscated; the rest of the app target remained R8-minified. Exact rules and the relevant mapping excerpt are in `evidence/candidate-3b-t122-makecredential-registration-failure-r8-release-api29-20261124/`. This is not proof of production signing or production mappings.

## Result

`Ctap2MakeCredentialRegistrationFailureReleaseT122ProbeTest#registrationFailureUsesConfiguredReleaseWriterWithoutSensitiveValues` passed 1/1. The synthetic registration failure returned CTAP status `0x27`; the event completion callback finished and the ceremony lock was released. The Fido2Initializer-configured private writer contained the fixed message `Registration failed or was cancelled`, offered algorithm metadata `-7`, and `credProtect policy=3`. Synthetic RP, user, display-name, credential and error markers were absent. The observed protocol metadata remains subject to independent policy review.

## Candidate and build identity

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Handler source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- `diagnosticRelease` target APK SHA-256: `1b1dee3862c0e8d7a017eb5fa630098e7b00783d05ac137ac359e060a0341376`.
- Instrumentation APK SHA-256: `f27505bf4d67d18c74114f88ddd6d746409b1a119ee7e36e90707f205a7cf9eb`.
- Target package: `com.chimali.diagnosticrelease`, non-debuggable; development signing.

## Reproduction

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.Ctap2MakeCredentialRegistrationFailureReleaseT122ProbeTest' --console=plain --no-daemon
```

JUnit XML, test source, temporary R8 rules, mapping excerpt, sanitized observations and device/build facts are retained in the linked bundle and hashed in `evidence/index.md`.

## Limits

One synthetic failure terminal was exercised. No real credential, authenticator, Bluetooth/GATT peer, production signing, production mapping, other Android/OEM cohort, release rotation/fallback, direct sink, or process-death behavior is covered. T122 remains open.
