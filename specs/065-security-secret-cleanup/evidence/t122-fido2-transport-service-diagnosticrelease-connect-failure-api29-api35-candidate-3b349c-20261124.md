# FIDO2 transport service connect-failure diagnostics in diagnosticRelease — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, candidate SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- Build: isolated `diagnosticRelease` variant; release-derived, non-debuggable, R8-minified and resource-shrunk. The target APK and AndroidTest APK SHA-256s, build command and R8 mapping excerpt are in `candidate-3b-t122-fido2-service-diagnosticrelease-api29-api35-20261124/build-facts.txt`.
- The temporary provider and instrumentation test are preserved in that bundle. They were removed from the workspace after execution; neither is part of the frozen product candidate.

## Procedure and result

The isolated target's application had already installed the real `Fido2Initializer` writers. A non-exported, diagnosticRelease-only same-DEX provider replaced the `Fido2Transport` dependency with a synthetic failure, started the actual `Fido2TransportService`, and waited for its connect-failure diagnostic. The AndroidTest called that provider without linking to service classes across the target/test R8 boundary.

The target reported `FLAG_DEBUGGABLE` false. On both cohorts the fixed `Transport connect failed` record appeared in the app-private crash log, with the unique synthetic exception marker and `password=` text absent. The instrumentation separately queried the target PID's Logcat: the fixed diagnostic count was zero, as expected for this release-derived configuration.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2/API 29 | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-fido2-service-diagnosticrelease-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `8B90A5F27C2E23898197ADCA8194DE142DFFFAA26871FE11B33097EF2CE25126`) |
| Android 15/API 35 AOSP ATD emulator | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-fido2-service-diagnosticrelease-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `F10D9480CCBE6B1813E70E8CFF73F199691C240AFDECCB901757FBC1205A52A9`) |

Sanitized test-tagged excerpts retain the private-log line and zero target-Logcat label count for API 29 (`api29-sanitized-output-excerpts.txt`, SHA-256 `43E6E02D35DCA86DD3CDA84F412087A6790A272309A5C749CAACE647F027D7DE`) and API 35 (`api35-sanitized-output-excerpts.txt`, SHA-256 `7582C6A43586E3CED55C4D7DC2414430CB6D1ED7B13DAEB27316E26C5F17A273`). The test-tagged excerpt is harness output, not an application diagnostic destination.

The diagnosticRelease mapping shows `CredentialRepositoryImpl -> re0` and `Fido2Database -> jz0`, while the manifest-declared service component and probe provider retain their names. This confirms that the target uses R8 mapping; it does not imply the component itself had to be renamed.

## Scope limits

This provides release-derived, minified destination evidence for one synthetic transport connect-failure branch and the two named Android cohorts. The isolated `diagnosticRelease` APK uses a diagnostic package identity, a test-only same-DEX provider that changes branch reachability, and the repository's development signing configuration; it is not the production-signed delivery APK and does not establish ordinary product APK reachability. No physical Bluetooth radio, peer or production transport was used. Other service lifecycle branches, Android versions/OEMs, writer rotation/fallback from this service path, iOS and the wider T122 emitter/destination inventory remain open. T122 remains unchecked.
