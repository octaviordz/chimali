# MakeCredential diagnostics through current, rotated and fallback crash-log destinations — candidate 3b, API 29

## Scope

This probe exercised a candidate `Ctap2MakeCredentialHandler` invalid-CBOR failure through the application-configured `LocalCrashReportingLogWriter` in a non-debuggable, R8-minified/resource-shrunk `diagnosticRelease` app on physical Xiaomi Mi A2/Android 10/API 29. The target is development-signed and is not a production delivery build.

Temporary test-only keep rules preserve the initializer, handler and direct reflection dependencies so the test can invoke the handler. These classes are not fully obfuscated; the broader target remains R8-minified. The exact rules and mapping excerpt are bundled. The app's normal startup initialized the configured writer before the test altered its isolated internal log path.

## Result

`Ctap2MakeCredentialFallbackReleaseT122ProbeTest#handlerFailureUsesRotatedPrivateFileThenFixedStderrFallback` passed 1/1. On the first synthetic request, the handler returned status `0x12`. The test prefilled the current crash log with synthetic data larger than 5 MiB; the handler diagnostic caused rotation into `fido2_crash_log.bak`, then wrote the fixed message `MakeCredential failed with a FIDO2 error` to the new current file. The raw request marker was absent from that current file.

The test then replaced the isolated `filesDir/logs` directory with a regular file and repeated the request. The handler again returned `0x12`; the writer emitted the fixed direct fallback `CrashReportingWriter: local log unavailable` to captured `System.err`. The fallback omitted the synthetic request marker, malformed-request detail and synthetic filesystem path. The rotated filler contained only synthetic test data.

## Build identity

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Handler source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- `diagnosticRelease` target APK SHA-256: `677b583607cb2d4ae9a4821e64da0e755a1576cebea94803a9885671ec5a5f61`.
- Instrumentation APK SHA-256: `f5d19042595ea6f3130f1b6042b16b98828a32317c8a55f01bcd87c7fd502d90`.
- Target package: `com.chimali.diagnosticrelease`, non-debuggable; development signing.

## Harness retries

Two earlier attempts failed before reaching the emitter because the test lacked keep rules for the R8-renamed handler dependencies. The first showed `NoSuchFieldError` (`v01`); the next showed `ClassNotFoundException` for `CborCodec`, whose mapping was `n20`. The corrected probe with the explicit test-only keep seam passed. The Gradle XML files for the two failed attempts were overwritten by the passing rerun; the bundle retains a timestamped summary of the observed errors, not the original raw XML.

## Reproduction

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat :app:connectedDiagnosticReleaseAndroidTest '-PchimaliTestBuildType=diagnosticRelease' '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.Ctap2MakeCredentialFallbackReleaseT122ProbeTest' --console=plain --no-daemon
```

JUnit XML, test source, sanitized observations, retry history, temporary rules, mapping excerpt and device/build facts are retained in `evidence/candidate-3b-t122-makecredential-rotation-fallback-r8-release-api29-20261124/` and hashed in `evidence/index.md`.

## Limits

This covers one synthetic invalid-CBOR error emitter, one API 29 device, and one destination path. It does not establish production signing/mappings, other MakeCredential branches, real authenticator/Bluetooth behavior, other Android/OEM cohorts, or all direct/fallback sinks. T122 remains open.
