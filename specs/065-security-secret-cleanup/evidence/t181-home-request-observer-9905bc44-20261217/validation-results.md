# Validation results

- Candidate commit: `9905bc4449790f4e83ca3cebd25983f60e08e59d`
- Candidate tree: `1d6257c8eede2b91be9cf62f7087d7adbf24adc4`
- Commit parent: `a221f970f60c568bbf46b35ce3bb38351773e84f`
- Focused host test rerun after commit: `:feature:fido2:testAndroidHostTest --tests=com.chimali.fido2.presentation.navigation.PendingRequestNavigationTrackerTest --offline --no-daemon --console=plain`
- Focused test result: Gradle `BUILD SUCCESSFUL`; 56 tasks, 5 executed and 51 up-to-date. JUnit XML: 4 tests, 0 failures, 0 errors, 0 skipped.
- Focused style/static checks: `:feature:fido2:ktlintAndroidMainSourceSetCheck :feature:fido2:ktlintAndroidHostTestSourceSetCheck :feature:fido2:detekt --offline --no-daemon --console=plain` passed.
- Commit hook: full local CI passed, including Ktlint, Detekt, release lint, manifest security checks, compile-all, unit tests, and KMP Android host tests. Hook repeated the checks as pre-commit validation and passed.
- The worktree contains unrelated pre-existing changes. Only the four listed FIDO source/test files were staged in commit `9905bc44`; no clean-checkout run is claimed. Hosted integration was not run.
- No emulator or physical-device lifecycle run was performed for this packet.
