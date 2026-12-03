# T168 Benchmark Worktree Validation — 2026-12-01

## Scope and identity

This is implementation-worktree validation, not evidence for a refreshed candidate. The worktree is based on candidate commit `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09`, but the benchmark source is modified and uncommitted. The source used for the successful device run had SHA-256 `cb951d44c1a1ec06c7d5e1342b8f74b50ac7c0a7df7841b7760e83d449cc1678`; after that run, imports were reordered to satisfy KtLint. The final source SHA-256 is `7485458c12bf2dc60249fd5cf316d4c41e503c8b5cdd0f68d9e91c20814173e8`. The final source passes `:macrobenchmark:compileBenchmarkKotlin` and `:macrobenchmark:ktlintCheck`.

The worktree removes UI text from assertion failure messages, reads only visible synthetic benchmark titles for list assertions, and recognizes Android permission denial labels including `DON'T ALLOW`, `DON’T ALLOW`, and `DENY`. Candidate `0fef38a` still contains the broad visible-TextView failure-message interpolation identified in the separate candidate review addendum.

## Instrumentation results

Command: `ANDROID_SERIAL=2ac6876 .\gradlew.bat :macrobenchmark:connectedBenchmarkAndroidTest`

On the physical Xiaomi Mi A2 (API 29), `scrollCredentialList` passed: 1 test, 0 failures, 0 errors, duration 182.188 seconds. The macrobenchmark completed five iterations and emitted five Perfetto traces. The app target uses the isolated `com.chimali.benchmark` application ID; the fixture uses synthetic benchmark titles and password values. No candidate-coverage or performance-threshold claim is made from this validation.

The Android test XML is `macrobenchmark/build/outputs/androidTest-results/connected/benchmark/TEST-Mi A2 - 10.xml`, SHA-256 `756306c98a4d37c30e0c7a6dc91773422e5761fa299bc54a441af0663c791b90`.

Trace files remain in ignored build output and are not copied into Git:

| Iteration | Trace SHA-256 |
| --- | --- |
| 0 | `42748273387a4025a7b10eb3786a7266e526301e8449bbb255aef3073361262b` |
| 1 | `6d6e0d93c199685b2288abc48295661f3cf2f07c73444a8965f8b22ab673a691` |
| 2 | `de74c5e513e94f93dccb34bd236c2a5fc195a876bf6944164d7528e59757dbf4` |
| 3 | `7fae3ed54255742714ef6b39ec27558b1075651c39fe5410eaff58ffef3669e0` |
| 4 | `d6e0bf51355c6be5a5bdccdacb6d354271d7689da52a0640443c83e2ac694df1` |

## Failed emulator attempts and limits

An API 35 emulator attempt first exposed an onboarding issue: its permission controller displayed `DON’T ALLOW`, which the prior helper did not recognize. After adding denial-label matching, the emulator advanced past onboarding but failed in AndroidX `FrameTimingMetric` with `Observed no expect/actual slices in trace`. The emulator result is not a product-code pass and does not establish benchmark-metric support on API 35 ATD.

This validation does not change the historical candidate review, the canonical inventory, or any reviewer disposition. The worktree fix requires a refreshed, committed candidate before candidate-bound review or evidence can use it. T168 remains open.
