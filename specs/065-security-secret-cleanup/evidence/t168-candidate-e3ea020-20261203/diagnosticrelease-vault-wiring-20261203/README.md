# T168 diagnosticRelease vault/passkey wiring run — 2026-12-03

## Identity

- Candidate commit: `e3ea020ad9e2610af0a0d21e9754615f0ec18751`
- Candidate tree: `53b4aa7e157181780fe75cd285e9dd16c8838448`
- Branch: `codex/sec065-t168-remediation`
- Worktree was clean for the committed run.
- Diagnostic keep-rule SHA-256: `B427FC93B51CDDE16B039298F79296052E81C1EB359B2E604275FEC94B629007`
- App APK SHA-256: `9155B0507927CFD344C68A32CDBFBF1405A578CCFABED79320B5F36175B2BAB0`
- Instrumentation APK SHA-256: `E41084A93C66C2124D66AD4256DAF55A29C45158262B8346E1DF596EAADD8473`

## Execution

Command:

```text
.\gradlew.bat -g D:\packages\gradle -PchimaliTestBuildType=diagnosticRelease '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.di.VaultPasskeyWiringTest' :app:connectedDiagnosticReleaseAndroidTest
```

The `diagnosticRelease` app APK was non-debuggable, minified and resource-shrunk, and used the isolated `com.chimali.diagnosticrelease` package with the development/debug keystore. The same five synthetic `VaultPasskeyWiringTest` cases passed on both devices:

- Physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`: 5 tests, 0 failures, 0 errors, 0 skipped.
- Android 15 AOSP ATD emulator, API 35, serial `emulator-5554`: 5 tests, 0 failures, 0 errors, 0 skipped.

The cases cover owned-state clearing on success and exception, synthetic vault deletion, qualified aggregate graph construction, production clipboard binding resolution, and synthetic vault/passkey persistence.

## R8 seam and limits

The first diagnostic runs exposed app/test APK linkage failures: R8 removed or renamed symbols that the separate test APK referenced directly. The final diagnostic-only rule preserves `com.chimali.core.database.**` and the `MasterSeedProvider` interface so the isolated synthetic suite can link. This rule is loaded only by the `diagnosticRelease` build type; the ordinary `release` build type does not include it. It is a diagnostic test seam and does **not** demonstrate production R8 retention or production signing behavior.

The test uses synthetic data and the isolated diagnostic package. It does not establish clipboard lifecycle behavior, secure erasure, OS/provider/native storage absence, OEM behavior, production signing, or independent security-review acceptance. Existing installed packages `com.chimali` and `com.chimali.diagnosticdebug` were left untouched. The connected test task left no `com.chimali.diagnosticrelease` or `com.chimali.diagnosticrelease.test` package installed on either device. A pre-existing `com.chimali.diagnosticrelease.t122probe` package on the Mi A2 was not changed.

This result is supplemental to, and does not replace, the 347-row independent review. Earlier coverage and heap evidence remain bound to their recorded candidate identities; this run is bound only to commit `e3ea020...`. T168 remains open.

## Reports

- [`mi-a2-api29-results.xml`](mi-a2-api29-results.xml)
- [`api35-atd-results.xml`](api35-atd-results.xml)

