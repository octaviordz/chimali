# T121 MainActivity foreground owner boundary scope — candidate 3b

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Usage: `U-APP-FOREGROUND-SESSION-001` (`CLS-KEY-001`, mnemonic/session owner).
- Candidate source: `app/src/main/kotlin/com/chimali/MainActivity.kt`, SHA-256 `62059B98D1B86964D582004252C348FAE220F7E60DCA742E5296E8241A05AC9E` (verified against the clean candidate worktree).

## Boundary applicability finding

This usage is specifically `MainActivity.onStop` foreground seed-owner cancellation. The method calls `MasterSeedProvider.cancelSessionOwners(MasterSeedOwnerKind.FOREGROUND)` and then delegates to `super.onStop()`. It does not accept, render, serialize, normalize, copy to clipboard, notify, or log mnemonic text. Its `CLS-KEY-001` value is a seed; the canonical boundary register states seeds do not qualify for the platform UI text exception. On this source-level scope, no registered BND-UI, BND-SYS, or BND-ERR text/provider boundary is applicable to this lifecycle trigger. This is an implementation-authored applicability rationale, not an independent reviewer disposition.

## Outcome evidence and limits

The committed candidate `StartupTest.appCreatesAndAttachesComposeContentOnStartup` asserts that Compose content is attached and shown; it does not exercise `onStop` or assert foreground-owner cancellation. The candidate product test source still has no permanent `MainActivity.onStop` assertion. A separate temporary instrumentation probe, retained in `t121-mainactivity-onstop-owner-cancellation-candidate-3b349c-api29-api35-20261125.md`, passed this one callback transition on physical API 29 and AOSP API 35: it observed the foreground owner cancelled while an authenticator owner remained active. Existing provider owner tests and this narrow probe do not prove lifecycle behavior on every stop/interruption path.

Thus the boundary rationale is source-scoped. The specific onStop foreground-owner cancellation result is now observed in one temporary diagnosticDebug probe across two cohorts, but cancellation completion, actual secret-buffer release/erasure, admitted borrower settlement, other terminal events, release/R8 behavior, and independent semantic review remain Unverified. Do not transfer older dirty-worktree observations as candidate evidence. T121 remains open.

## Reproduction

Compare the source SHA against a clean worktree at the candidate commit. Inspect `MainActivity.onStop`, `docs/security/platform-text-boundaries.md` principles and BND rows, and `app/src/androidTest/kotlin/com/chimali/StartupTest.kt`. The supplemental runtime probe is described separately; neither report changes candidate product source, and neither is independent reviewer acceptance.
