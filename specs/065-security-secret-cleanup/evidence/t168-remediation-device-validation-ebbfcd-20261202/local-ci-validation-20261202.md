# T168 local CI validation receipt

Date: 2026-12-02

## Identity and invocation

- Worktree: `D:\temp\chimali-sec065-remediation-ebbfcd`
- Branch: `codex/sec065-t168-remediation`
- Base commit: `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47`
- Committed tree: `3e6f40f7deaaab2ef1630c6b4a3202e7c0839b9a`
- Invocation: `tools/local-ci.ps1 -NoFix -NoConfigurationCache`
- Result: exit code 0; pipeline completed successfully in 128.34 seconds.

## Phase results

- KtLint: passed.
- Detekt: passed.
- Release lint: passed.
- Debug/release manifest processing: passed.
- Merged-manifest policy verifier and fixture suite: passed; valid current policies and synthetic cross-platform policy accepted, 16 negative fixtures rejected.
- Compile all: passed.
- Unit tests: passed.
- KMP Android Host tests: passed; Gradle reported 69 actionable tasks, 5 executed and 64 up-to-date.

## Limits

This is a local run against the dirty implementation worktree, not candidate-bound evidence. Local CI explicitly states hosted integration remains Unverified until the complete `tools/integration-ci.ps1` run. It does not establish production signing, device/OEM behavior, runtime backup transfer, heap/provider/native cleanup, or independent review. T168 remains open.
