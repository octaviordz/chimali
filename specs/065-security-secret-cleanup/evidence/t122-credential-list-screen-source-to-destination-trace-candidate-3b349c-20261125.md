# T122 CredentialListScreen source-to-destination trace — candidate 3b

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- `CredentialListScreen.kt` SHA-256: `2D495C79C04CA5DEAD70AFCBCED0178B8C93CC2D8FC03D187419C1514695475B`.
- `Fido2Initializer.kt` SHA-256: `8B352B6AAFF0F3682E53336E8513B1B45DE9E2810B6771A05335619C94E8C5DB`.
- `LocalCrashReportingLogWriter.kt` SHA-256: `AC8BB158F7ADE974F93937006A50B839830BE530E11A0EF8B547AF3E43C32036`.
- `PrivacyScrubbingLogWriter.kt` SHA-256: `A85DF698762A984A2EAF5D76F25B4312DC7535B79C79E8F3C91D38E6839E8518`.

## Emitter and value provenance

The exact candidate contains one active logging call in `CredentialListScreen.kt`. It is `Logger.d` with the fixed message `CredentialList: Biometric prompt fallback/dismissed`; no credential, username, RP ID, exception or other variable is interpolated.

## Configured destination behavior

`Fido2Initializer.init` adds a `PrivacyScrubbingLogWriter(LogcatWriter())` only when `com.chimali.core.common.isDebug` is true. It always configures `LocalCrashReportingLogWriter`. That writer returns without writing when severity is below `Severity.Info`, so this `DEBUG` message is not written to the private crash file. In a non-debuggable release, the initializer configures no Logcat writer and the private writer drops this call; no configured destination emits this message in that build.

This source/configuration chain makes a private-file probe inapplicable for this particular DEBUG emitter. It does not establish behavior for other messages, logger configurations, or unrelated destinations.

## Runtime corroboration and limits

The existing exact-candidate biometric-fallback UI probes on physical Mi A2/API 29 and API 35 AOSP observed the fixed message in process Logcat and omitted synthetic username/RP markers. Those are debug/test configured destinations; they do not independently exercise R8 or production signing. The destination conclusion above comes from the exact-candidate logger configuration and writer severity guard, not a diagnosticRelease runtime test.

The implementation-authored trace does not provide an independent disposition or close T122.
