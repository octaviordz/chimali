# T168 teardown refactor device validation — local worktree

This supplemental evidence records the post-Detekt-refactor run of `VaultPasskeyWiringTest` on the Mi A2/API 29 and API 35 Android ATD. Both device reports show 4 tests, 0 failures, 0 errors, and 0 skipped tests.

`validation.json` binds the run to the source and APK hashes and records the exact dirty worktree base. The worktree contained uncommitted changes; this is implementation-worktree validation, **not candidate-bound evidence**. The `shrunkDebug` variant is debuggable, so AGP disables R8 optimization and obfuscation. All test records were synthetic and isolated.

The same worktree then passed `tools/local-ci.ps1 -NoFix -NoConfigurationCache` in 170.14 seconds: KtLint, Detekt, release lint, compilation, unit tests, and KMP Android Host tests. This evidence does not establish hosted integration, production signing/R8, heap/provider/native erasure, live HID behavior, or release readiness. T168 remains open.
