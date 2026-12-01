# T168 app instrumentation state-ownership cleanup validation

Date: 2026-12-01

This validation used `C:\temp\chimali-sec065-candidate-device-31a7a33-20261201`, a modified worktree at candidate base `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` / tree `b0318380cb0466f59bf8ece7be91c73a81570a03`. The two app-test isolation changes and returned-state cleanup change are uncommitted; this is not an exact-candidate capture or independent review.

## Change validated

`VaultPasskeyWiringTest` now uses per-test DataStore and encrypted database locations and a synthetic master-seed provider. It also treats aggregate-returned `VaultState` and `PasskeyState` values as caller-owned: helper methods clear each state after assertions and after command execution using `clearSensitiveMemory()` or `eraseSensitiveMetadata()`. This includes read results, command results, deletion verification, and test cleanup. It no longer discards mutable aggregate state owners without erasing them.

`LeakCanaryMnemonicOwnerTest` similarly uses unique preferences/database locations so the synthetic heap-audit graph cannot conflict with the normal app graph's persistent files.

## Validation

- The first combined validation command stopped before device tests because KtLint caught indentation in the newly added test helper call. The indentation was corrected; the final static command passed, and the connected instrumentation suite was then run separately and passed. The initial failed command is retained as `initial-indent-check.txt` for traceability.
- `:app:connectedShrunkDebugAndroidTest` completed on physical Xiaomi Mi A2 / Android 10 / API 29 and API 35 ATD.
- Each device XML reports **22 tests total, 0 failures, 0 errors, 4 gated heap-audit tests skipped** (18 passed, 4 skipped).
- `:app:ktlintAndroidTestSourceSetCheck`, `:app:ktlintCheck`, and `:app:detekt` passed.
- Post-run `pm path` checks returned no paths for `com.chimali.shrunk` or `com.chimali.shrunk.test` on either device. Gradle removed these disposable packages, which also removed their synthetic app-private data. No user app package was cleared or uninstalled.
- No HPROF was captured.

## Artifact hashes

| Artifact | SHA-256 |
| --- | --- |
| `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt` | `3E4E515EC7B1F64D8CCFB12F476E862371E7F4C0A46541E3977B95D77DFFE448` |
| `app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt` | `370F79FE621BAA207690B4E98166B01EBB49DA7BD4BF8E22396B9197C1659C2C` |
| API 35 instrumentation XML | `88AC0AE1CE0DEDF78C8FFEC7436FED329AEF972A31113F7D9FE6D29F429CDA00` |
| Mi A2 API 29 instrumentation XML | `826A7FB76691E937DEC6FC4D290EDBB4C78007FF3F3833671A6B8B75E2085FD9` |

## Limits

The `shrunkDebug` configuration is debuggable; Android disables code optimization and obfuscation, so this does not validate production R8 or signing. The four heap-audit cases were gated and skipped, and no HPROF was produced. This worktree run does not replace a clean candidate capture, target refresh, canonical coverage comparison, or independent row review. T168 remains open.
