# T181 focused host evidence run

- Candidate commit/tree: `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / `74bd66f8195204095968b0484127be29b6643e24`.
- Worktree: `D:/octav/source/repos/.worktrees/chimali/sec065-t176-c90dcff6`. It contains other tracked and untracked changes. Every listed owner/test source and build input was checked against the candidate Git blob and matched; this is not a clean-checkout or whole-suite claim.
- Task: `:feature:fido2:testAndroidHostTest`, filtered to the eight classes in `row-report-crosswalk.csv`; 18 tests, 0 failures, 0 errors, 0 skips.
- Runtime: Gradle 9.6.0 direct distribution; JetBrains JBR 21.0.10+1-1163.105-jcef; Windows x64; offline; no daemon; no configuration cache; forced task rerun; existing dependency cache used read-only.
- Complete console record: `gradle-console.log`. It records Gradle deprecation/opt-in warnings and the Android `shrunkDebug` warning; no device or runtime/heap capture was performed.
- Results: eight JUnit XML reports in `reports/`, each hash-bound in the crosswalk.

These reports are current-candidate host evidence, not c90 execution evidence. They do not resolve iOS, BLE-peer, device, clipboard minified, provider/OS/IME, heap, release-signing/R8, hosted integration, or task-wide gates. Independent row dispositions remain pending.
