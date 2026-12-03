# Aggregate returned-state cleanup tests

Date: 2026-12-01

This modified-worktree follow-up closes test-owned mutable-state buffers after assertions in Vault aggregate replay/service tests and passkey aggregate replay/service tests. It changes tests only; production behavior is unchanged.

## Validation

- Worktree base: candidate `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` / tree `b0318380cb0466f59bf8ece7be91c73a81570a03`.
- `:core:data:testDebugUnitTest --no-daemon --console=plain`: 56 tests across 9 XML reports, 0 failures, 0 errors, 0 skipped.
- `:feature:fido2:testAndroidHostTest --tests com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest --no-daemon --console=plain`: 18 tests, 0 failures, 0 errors, 0 skipped.
- `:core:data:ktlintCheck` and `:feature:fido2:runKtlintCheckOverAndroidHostTestSourceSet`: passed.
- Executed in `C:\TEMP\chimali-sec065-candidate-device-31a7a33-20261201`. Two app instrumentation test edits were also present in that worktree, but are not compiled or exercised by these test tasks.

The XML reports and changed test-source hashes are listed in `SHA256SUMS.txt`. These tests are not candidate-bound because their source edits are uncommitted. They do not provide independent reviewer dispositions, production R8/signing evidence, or heap/provider/native erasure evidence. T168 remains open.
