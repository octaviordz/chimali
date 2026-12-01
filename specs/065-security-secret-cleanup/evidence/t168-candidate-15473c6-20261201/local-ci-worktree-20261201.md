# T168 Full Local CI — Modified Worktree (2026-12-01)

## Scope and identity

- Branch: `lab/or/chimali`.
- HEAD: `cc47ffebca82b082fb5a71511a72de6e22ce0c52` / tree `f3c59769b4a0892d8715ebdda6964f403516b935`.
- Candidate reviewed by G.H.: `15473c612ff89c472805f945170854afad6d0bc3` / tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`.
- The current worktree contains additional uncommitted source and test changes; this run validates the worktree, not the reviewed candidate.

## Validation

Command: `./tools/local-ci.ps1 -NoFix -NoConfigurationCache`

Result: **PASS**, completed in 147.05 seconds on 2026-12-01. The pipeline completed KtLint, Detekt, release lint, compile-all (including Android test sources and KMP Android Host Test sources), unit tests, and the configured KMP Android Host Test groups.

The first attempt stopped at Detekt because `LeakCanaryMnemonicOwnerTest` exceeded the configured `LargeClass` threshold after adding the Vault deletion heap scenario. Added a class-level `LargeClass` suppression with a comment explaining that the isolated heap-audit cases share synthetic marker roots. The complete rerun then passed. This is a test-maintainability exception, not a production security behavior change.

The command does not run connected-device tests, hosted integration CI, production signing acceptance, candidate coverage comparison, or independent review. No new device evidence is claimed. The earlier focused Vault repository cancellation test remains separately documented in `vault-cancellation-cleanup-worktree-20261201/`.

## Relevant modified source hashes

SHA-256 values for source files present during this validation are listed in `local-ci-worktree-20261201-SHA256SUMS.txt`. They include the test-only Detekt suppression, serializer temporary-buffer cleanup and tests, and Vault repository cancellation propagation and tests.

T168 remains open. The original candidate-wide **Do not approve** disposition and its 343 unresolved rows are unchanged.
