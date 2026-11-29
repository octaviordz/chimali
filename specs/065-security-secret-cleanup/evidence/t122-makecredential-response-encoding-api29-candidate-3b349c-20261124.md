# T122 MakeCredential response encoder diagnostic — API 29

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt`, SHA-256 `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`. The production source matched the candidate at probe time; the workspace has no product-source delta from this candidate.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, ADB serial `2ac6876`.
- Target APK: `diagnosticDebug`, isolated application ID `com.chimali.diagnosticdebug`, APK SHA-256 `A49805A6BBEE62FA89C86C169D017C711DC57B55E98A8D80BCDED4CC6BCE7E63`.
- Instrumentation APK SHA-256: `2E047FAFF5108D15CE2AB4923A3DB894B564DF8855CE55A1A769474227352105`.
- Temporary probe source SHA-256: `486AB8A0F9D05D925CC95E11EFB6FB74A48A2FFD00E3C17E7D50C3AEC531AF03`.
- JUnit XML SHA-256: `F0444A2034ABFDA4060C4E082EEC9E6019B111144E4A78438F168E4E4AA19D33`.

## Procedure and observation

Built `:app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug`, then ran the single `MakeCredentialResponseEncodingT122ProbeTest` on the Mi A2 with `:app:connectedDiagnosticDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.MakeCredentialResponseEncodingT122ProbeTest -PchimaliTestBuildType=diagnosticDebug`. Build succeeded; the test passed 1/1.

The test creates an in-memory synthetic `AttestationObject` with `fmt="none"`, a synthetic origin marker, and small synthetic authenticator data. It reflectively invokes the private response encoder, confirms a nonempty protocol response, and checks instrumentation-process Logcat between unique start/end markers. Both fixed diagnostics (`attestation encoded authDataLen=` and `MakeCredential CBOR response:`) appeared; the synthetic origin marker did not. The returned encoded array and attestation owners are erased in `finally`.

The temporary probe explicitly installs the same `PrivacyScrubbingLogWriter(LogcatWriter())` and `LocalCrashReportingLogWriter(AndroidLogDirectoryProvider(context))` writer types used by `Fido2Initializer`; it does this in the instrumentation process because that is where the reflected handler is invoked. The asserted destination is process-scoped Logcat. This supplements, but does not replace, the existing API 29/API 35 invalid-CBOR probes that observed the application-initialized configured writers.

The first harness attempt expected these DEBUG messages in the private crash file and failed at that assertion before checking Logcat. DEBUG messages are filtered from the private writer by its configured minimum severity. That harness-only failure and its output are retained as `candidate-3b-t122-make-credential-response-encoding-api29-20261124/first-attempt-private-log-assertion-failure.txt`; it is not treated as a product failure. The corrected Logcat probe passed.

## Scope and limits

This is synthetic encoder-only evidence. It starts no registration ceremony and uses no authenticator, camera, or Bluetooth. It demonstrates the two fixed DEBUG messages reaching the diagnosticDebug instrumentation process Logcat for this code path. It does not establish the target application process's writer initialization for this method, diagnosticRelease output (where DEBUG is filtered), private-file or rotated-file output, fallback/direct sinks, real authenticator behavior, or other MakeCredential terminal branches. Those remain Unverified; T122 remains open. Temporary test source and diagnostic package were removed after the run; the Mi A2 package list contained no `com.chimali.diagnosticdebug` package.
