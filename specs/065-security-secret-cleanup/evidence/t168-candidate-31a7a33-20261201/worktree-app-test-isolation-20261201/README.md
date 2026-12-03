# T168 isolated app-test worktree validation

Date: 2026-12-01

This supplemental validation is for local worktree changes based on commit `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` (tree `b0318380cb0466f59bf8ece7be91c73a81570a03`). It is not bound to a new candidate commit, is not an independent review, and does not close T168.

## Change validated

The synthetic heap-audit Koin graph uses a unique preferences file in the instrumentation package cache and a unique encrypted database filename per test invocation. Vault/passkey wiring and persistence assertions use an isolated graph with per-invocation preferences and database paths plus a synthetic seed provider. The tests do not open or overwrite the app's ordinary `vault.db`. No device app data was cleared. After validation, Gradle removed the test target packages; `run-as com.chimali.shrunk` reported the package absent on both devices.

Working-tree source SHA-256:

- `app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt`: 370F79FE621BAA207690B4E98166B01EBB49DA7BD4BF8E22396B9197C1659C2C
- `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt`: E412691B0CA75B557877324EB7C050A103FEAD09565D37C29C1414090BE35E91

## Validation results

Command, run from isolated C: worktree:

`gradlew :app:connectedShrunkDebugAndroidTest --no-daemon --console=plain`

- Mi A2, Android 10 / API 29: 22 tests, 0 failures, 0 errors, 4 gated heap-audit tests skipped.
- Android API 35 ATD emulator: 22 tests, 0 failures, 0 errors, 4 gated heap-audit tests skipped.
- The heap-audit tests were skipped because no heap-audit run ID was supplied; this run captured no HPROF.
- `:app:ktlintCheck`: passed.
- `:app:detekt`: passed.

The earlier trusted candidate capture `130f73bd-5308-401c-8720-518168fafe58` remains preserved as incomplete. Its app instrumentation failures motivated this isolation fix. The fix has not yet been committed, candidate-captured, or independently reviewed. The full app-suite pass does not resolve the failing required FIDO tests on current protected main, outstanding runtime/heap review rows, production signing/R8, or overall T168 gates.
