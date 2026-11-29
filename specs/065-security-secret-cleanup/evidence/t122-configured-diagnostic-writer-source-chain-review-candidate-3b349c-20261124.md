# Configured FIDO diagnostic writer source-chain review — candidate 3b

## Scope and identity

Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.

| Source | Candidate SHA-256 |
|---|---|
| `app/src/main/kotlin/com/chimali/ChimaliApplication.kt` | `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt` | `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/LocalCrashReportingLogWriter.kt` | `ac8bb158f7ade974f93937006a50b839830be530e11a0ef8b547af3e43c32036` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/PrivacyScrubbingLogWriter.kt` | `a85df698762a984a2eaf5d76f25b4312dc7535b79c79e8f3c91d38e6839e8518` |
| `feature/fido2/src/commonMain/kotlin/com/chimali/fido2/util/logging/PrivacyLogScrubber.kt` | `b5105885eca0fcde0109fe8cfcd44f118837a25a888ca2f6720a5ef6059f7e48` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/AndroidLogDirectoryProvider.kt` | `5b1fd37ad9892f21f0e5fca5ce330f721fd14bc39ad99301a678da4db9400d1a` |

These are the exact-candidate source-inventory SHA-256 values; the current product-source diff against the candidate is empty for these files.

## Source findings

- `ChimaliApplication.onCreate()` starts Koin without an explicit logger; the source comment says this preserves the default `EmptyLogger`, then calls `Fido2Initializer.init()`, then starts `ProcessTransportSelection`'s asynchronous preference snapshot. This orders that known asynchronous FIDO operation after writer setup. It does not prove every lazy module initializer or framework/provider path is silent before setup.
- `Fido2Initializer` clears a stale authentication notification before configuring writers; that helper performs only a notification cancellation and has no application Kermit call. The initializer then installs the `PrivacyScrubbingLogWriter(LogcatWriter())` only when `isDebug`, and always installs `LocalCrashReportingLogWriter` using `context.filesDir/logs`. Its warm-up coroutine starts after writer installation.
- The Logcat wrapper substitutes a fixed `Fido2` tag, applies `PrivacyLogScrubber` to the message, and replaces any throwable with a fixed throwable and empty stack. The local writer ignores the caller's tag, scrubs messages, writes only INFO and higher, includes only local timestamp/severity/fixed `Fido2` tag, and replaces throwable content with `[throwable details omitted]`. It does not serialize the supplied tag, throwable message, cause, stack, file path, or exception detail.
- Local output targets `fido2_crash_log.txt` under the app-private log directory. Rotation retains the current file and `.bak`; writer, rotation, and initialization fallbacks use fixed `System.err` labels without path or exception text. Per-emitter call-site review remains necessary: scrubber heuristics are not evidence that arbitrary dynamic messages are safe.

## Evidence comparison and disposition

The per-emitter register and candidate-bound probes already cover configured debug/test Logcat and app-private output, release-derived private output, current/rotated files, fixed fallback labels, and the direct `BaselineMeasurements` sink. The evidence includes physical Mi A2/API 29 and API 35 AOSP emulator cohorts; selected Logcat observations also include an API 35 ASUS and Moto API 33. Specific claims and narrower build/signing limits remain in the per-source register and individual run reports.

This implementer-side source-chain review confirms writer formatting/configuration invariants only. It does not certify all pre-initialization code, production signing, all 56 emitters' release reachability, asynchronous filesystem failure behavior, OEM filesystem semantics, full Logcat/system retention, or iOS/native output. Existing rotation failure, FIFO write failure and path-blocked fallback probes are bounded synthetic failures, not all filesystem failures. T122 remains open pending independent semantic review and remaining per-emitter/destination dispositions.


