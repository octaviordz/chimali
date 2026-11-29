# Fido2Initializer private-writer fallback in diagnosticRelease R8 — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production initializer source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt`; candidate source is unchanged.
- Production local writer/provider sources: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/LocalCrashReportingLogWriter.kt` and `AndroidLogDirectoryProvider.kt`; candidate source is unchanged.
- Application APK SHA-256: `A2667A553AADF48922A4550AD4789AC0CA1EB1C7A6EC03B87C2C5D3E6D0E3FB3`.
- Android test APK SHA-256: `97B057F52ED1B8D3AB2EE8D02A14D66723878F07845DE8E97DF40671A585CD0B`.
- Variant: non-debuggable, R8-minified, resource-shrunk `diagnosticRelease`, development-signed with isolated package identity `com.chimali.diagnosticrelease`.
- Temporary R8 keep seam: `-keep class com.chimali.fido2.Fido2Initializer { *; }`; see the retained rule/note and mapping excerpt. Exact production R8 mapping is not established.
- Command: `:app:connectedDiagnosticReleaseAndroidTest --console=plain --no-daemon --no-configuration-cache --no-problems-report --max-workers=1 -PchimaliTestBuildType=diagnosticRelease -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.Fido2InitializerFallbackDiagnosticReleaseT122ProbeTest`.

## Procedure and result

The test invoked production `Fido2Initializer.init()` with a `ContextWrapper` whose `filesDir` was an isolated cache root. It placed a regular file at the root's `logs` child to force `LocalCrashReportingLogWriter` to take its fixed `System.err` fallback. A synthetic CTAPHID_INIT message with a marker was passed through the configured logger. Assertions confirmed the fixed `CrashReportingWriter: local log unavailable` fallback, with the synthetic marker, isolated path and filesystem exception detail absent. The non-debuggable writer did not expose the message or CTAPHID_INIT diagnostic in process Logcat.

| Cohort | Result | Retained XML |
| --- | --- | --- |
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-fido2-initializer-fallback-r8-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `37C749C94C4DD21893367F33CECA4BC23DAE8A70F3CF841D1442FC55E4A0B778`) |
| Android 15/API 35 AOSP emulator | 1/1 passed, 0 failures/errors/skips | `candidate-3b-t122-fido2-initializer-fallback-r8-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `F4CD262E6831F5476401D6D0C94E3FEFB8F0BDB7C7A7A16802CF373F8626153B`) |

The first no-keep attempt failed before assertions with `NoSuchFieldError` because R8 removed the Kotlin initializer singleton field expected by the separately minified test APK. The retry added the temporary test-only keep seam above and passed. The test-only seam limits the R8 conclusion.

## Limits

This covers one release-derived fallback branch on a physical API 29 Mi A2 and an API 35 AOSP emulator. It does not establish exact production R8 optimization, production signing, OEM behavior, physical API 35, real Bluetooth, actual `ChimaliApplication` startup using the blocked directory, or fallback coverage for every emitter. The first physical installation displayed Google Play Protect's send-for-check prompt. “Don't send” was selected, the APK was not sent, and the rerun passed. The isolated diagnosticRelease packages were removed afterward. T122 remains open.

## Supporting artifacts

- `candidate-3b-t122-fido2-initializer-fallback-r8-api35-20261125/Fido2InitializerFallbackDiagnosticReleaseT122ProbeTest.kt` — SHA-256 `7595E9C5A0D03D59C7081AB072F06C164EDD2EA3E8D1113E4E62170FDC5D1B33`.
- `candidate-3b-t122-fido2-initializer-fallback-r8-api35-20261125/TEST-Mi-A2-API29.xml` — SHA-256 `37C749C94C4DD21893367F33CECA4BC23DAE8A70F3CF841D1442FC55E4A0B778`.
- `candidate-3b-t122-fido2-initializer-fallback-r8-api35-20261125/sanitized-output-excerpts.txt` — digest pinned in `evidence/index.md`.
- `candidate-3b-t122-fido2-initializer-fallback-r8-api35-20261125/r8-mapping-excerpt.txt` — SHA-256 `76BBFBE4924244E89C76E433B5F4D08F9B1503DDFF375971DE4B87D19C3A8D83`.
- `candidate-3b-t122-fido2-initializer-fallback-r8-api35-20261125/temporary-r8-keep-rule-and-harness-note.txt` — SHA-256 `EADA829E04848CBEF2A0657073E7CF09F8A1024D31FCCA0DC9A0F0BB48B1FC2E`.
- `candidate-3b-t122-fido2-initializer-fallback-r8-api35-20261125/build-and-device-facts.txt` — digest pinned in `evidence/index.md`.
