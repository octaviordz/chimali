# Clipboard receipt host verification — candidate 3b349c90

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Checkout: clean detached worktree at `D:/octav/source/repos/.worktrees/chimali/feature065-candidate-3b349c`.
- Command: `./gradlew.bat :core:common:testAndroidHostTest :core:common:ktlintCheck :feature:vault:testDebugUnitTest :feature:vault:ktlintCheck --console=plain --no-daemon`.
- Result: BUILD SUCCESSFUL; 107 actionable tasks executed. `AndroidClipboardManagerServiceTest` passed 33/33; `VaultViewModelTest` passed 19/19; zero failures, errors or skips in the two focused reports. Both Core Common and Vault KtLint checks passed.
- Duration: 1 minute 20 seconds. Android API 29/35 physical behavior and iOS native compilation/runtime were not part of this host run.

## Retained focused reports

| Test report | Result | SHA-256 |
|---|---|---|
| `candidate-3b-test-results/TEST-com.chimali.core.clipboard.AndroidClipboardManagerServiceTest.xml` | 33 tests, 0 skipped/failures/errors | `206f5d8f01557f4fa65f6c5c2c828d56fc5c622e109b46ceacc5ff6155537a80` |
| `candidate-3b-test-results/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml` | 19 tests, 0 skipped/failures/errors | `463760ab62f73095d4caf2efb567249d52da612d3861819897f2705b5831d0a3` |

This run revalidates the T117–T119 Android host and Vault caller regressions against the exact frozen source. It does not establish iOS runtime behavior, physical clipboard outcomes, full owner/outcome reconciliation, diagnostic destination coverage, repository coverage gates, or overall release acceptance. Those remain separate open tasks.
