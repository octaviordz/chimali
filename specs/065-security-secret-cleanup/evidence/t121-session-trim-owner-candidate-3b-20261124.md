# T121 application memory-trim owner reassessment — candidate 3b

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Usage: `U-APP-SESSION-TRIM-001`; classifications `CLS-KEY-001`, `CLS-KEY-003`; no registered platform-text/provider boundary applies to the application trim callback.
- Candidate source hashes from the exact-candidate inventory snapshot:
  - `app/src/main/kotlin/com/chimali/ChimaliApplication.kt`: `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5`.
  - `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletSessionMemoryPressure.kt`: `6e18edde3c57258d3dd433a813fdc6d7dac5b4ea7712d930abde376f89d04ccb`.
  - `app/src/test/kotlin/com/chimali/WalletSessionMemoryPressureTest.kt`: `59a9df36639f66dda06e67efa31f450722cf1d009bbd14ed8897a2bf8765a463`.
  - `app/src/androidTest/kotlin/com/chimali/WalletSessionMemoryPressureCallbackTest.kt`: `082ff9d0ca8c046345a7c97e1a7e643bccf144f9191cf7e52e357691d49fd2f8`.
- Candidate host result: `candidate-3b-app-results-20261122/TEST-com.chimali.WalletSessionMemoryPressureTest.xml`, 3 tests, 0 failures/errors/skips; SHA-256 `30F9B6C216268C036EEAB0DD4E2D86504204C08E23AA5A6513DED5E2B95505B1`.

## What the candidate host result establishes

`WalletSessionMemoryPressure.handle` calls the session clear callback before the GC hint for RUNNING_CRITICAL, BACKGROUND, and MODERATE; ordinary trim levels are no-ops; and the GC hint runs in `finally` when clear throws. The candidate `ChimaliApplication.onTrimMemory` source delegates to this policy and binds clearing to `masterSeedProvider.clearSession`.

## Limits

The three retained XML cases test the policy helper, not `ChimaliApplication.onTrimMemory`. At the time of this owner reassessment, no candidate-3b callback instrumentation result was retained; the prior three-cohort run names candidate `49e37f60` and is not promoted. A later focused candidate-3b follow-up is recorded in `t121-application-trim-callback-candidate-3b-20261124.md`: it directly calls `onTrimMemory` at three severe levels and confirms session-generation increments on API 29 and API 35. It does not demonstrate OS-delivered callbacks under memory pressure or active borrower cancellation completion. Heap roots and provider/native copies remain UnVerified. This bounded source/host reassessment does not close T121.
