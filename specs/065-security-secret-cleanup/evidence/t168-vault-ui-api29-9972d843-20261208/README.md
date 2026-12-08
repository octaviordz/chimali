# T168 candidate 9972 API 29 vault UI and lifecycle supplement

This author-generated supplement records a focused instrumentation run for candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6` (tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`). It supplies exact-candidate device evidence for five rows that the `d441834` review response left unresolved because their test suites were not mapped in its response.

## Result

Command:

```powershell
.\gradlew.bat :feature:vault:connectedDebugAndroidTest "-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.feature.vault.ui.navigation.VaultOwnershipNavigationTest,com.chimali.feature.vault.ui.VaultListScreenTest,com.chimali.feature.vault.ui.LabelManagerLifecycleCleanupTest,com.chimali.feature.vault.ui.VaultInputPolicyInstrumentationTest" --no-daemon
```

Gradle exited `0` (`BUILD SUCCESSFUL`). The retained JUnit report records **30 tests, 0 failures, 0 errors, 0 skipped** on the physical Xiaomi Mi A2, Android 10 / API 29 (`jasmine`, build fingerprint recorded in `run.json`). All four selected suites have zero failures, errors, and skips:

| Suite | Cases | Scope |
|---|---:|---|
| `VaultOwnershipNavigationTest` | 21 | Synthetic password, card, and note list/editor lifecycle, navigation, cancellation, save failure, and restoration flows. |
| `VaultListScreenTest` | 5 | Synthetic list semantics and detail smoke tests; one test checks the foreground cleanup status through its test service. |
| `LabelManagerLifecycleCleanupTest` | 1 | Clears an unsubmitted synthetic label draft on lifecycle stop. |
| `VaultInputPolicyInstrumentationTest` | 3 | Checks Android editor flags and autofill/input-connection policy for synthetic password, card, and note forms. |

The candidate test-source Git blobs are recorded in `run.json` and checked against the candidate commit by `verify-vault-ui.py`. The captured report SHA-256 is also checked.

## Reviewer reassessment requested

Please assess the candidate-bound tests for these prior unresolved rows:

- `U-VAULT-LIST-LIFECYCLE-ANDROID-TEST-001` and `U-VAULT-NAV-OWNER-TEST-001` — `VaultOwnershipNavigationTest`.
- `U-VAULT-LIST-RENDERING-TEST-001` — `VaultListScreenTest`.
- `U-SEC065-VAULT-010-LABEL-DRAFT-TEST` — `LabelManagerLifecycleCleanupTest`.
- `U-VAULT-INPUT-POLICY-TEST-SYNTHETIC-TEXT-001` — `VaultInputPolicyInstrumentationTest`.

This is supplemental author evidence. It does not change the reviewer-owned response or assign dispositions.

## Limits

- One physical API 29 device, `debug` instrumentation APK, synthetic values, and test-controlled in-memory vault storage; no production account, vault database, or real secret was used.
- The run was supplemental to canonical capture `e61b16ac-2fe0-45f9-8a40-47d6dd4c3166`; it is not represented as part of that capture.
- It does not establish Compose/framework heap retention, third-party keyboard behavior, OS clipboard-history removal, SQLite/WAL/native/provider/media erasure, production R8/signing, failure behavior outside the tested cases, or integration/release acceptance.
- The vault list clipboard test uses a test service and does not prove production clipboard delivery or automatic cleanup after process termination.
- T168 remains open pending candidate-specific independent review and the other unresolved runtime, heap, production, and integration requirements.
