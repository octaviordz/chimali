# T248 physical-corpus cleanup reassessment

## Candidate

- Commit: `71b95998651ddc4c005c839342e735689aaccb6b`
- Tree: `2f1e1f532a22c2f2e11b4c48d52c6822ac623056`
- Parent: `8e9c25f75a5346f7167bb088ad831b115b8aa5c0`
- Branch: `codex/r5-fido-cleanup-followup`

This packet requests a focused reassessment of the R6 rejected T188 row `USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001`. Preserve R6 and all previous review artifacts unchanged. Do not transfer dispositions between candidates or rows.

## Remediation summary

`FidoBlePhysicalCorpusClientDeviceTest.kt` now hands the singleton `PhysicalCorpusVectors` to `withOwnedResource` before privileged shell-permission setup. The guard retains the acquired owner and attempts setup release and buffer clearing on success or failure. The device test marks permission adoption attempted before calling Android, so release is attempted even if adoption throws. Clearing still runs if permission release throws.

`OwnedResourceCleanupTest.kt` injects a setup/adoption failure and retains all six original array references; it asserts each original array is zeroed, setup release was attempted, and the action was not entered. A second case asserts clear still runs when setup release fails. The helper preserves the primary failure and adds cleanup failures as suppressed exceptions.

## Validation recorded

- Focused host report: 2 tests, 0 failures, 0 errors, 0 skips. See `reports/TEST-OwnedResourceCleanupTest.xml`.
- `:feature:fido2:compileAndroidDeviceTest`: passed.
- Host and device-test ktlint checks: passed.
- Detekt: passed in the repository pre-commit pipeline.
- Release lint, build manifest checks, merged-manifest policy checks, compile-all and KMP Android host tests: passed in the repository pre-commit pipeline.
- Commit hook completed successfully before commit `71b9599` was created.

These are local checks. No physical BLE peer/corpus run was performed. This packet does not establish BLE stack/native/platform erasure, production signing/R8, hosted integration, release acceptance or overall T181/T188 closure.

## Reviewer requested disposition

Reassess only the corrected candidate’s T188 physical-corpus client row. State whether the permission-adoption failure path now retains ownership and clears each of the six original arrays, whether the cleanup/error precedence is adequate, and whether the included tests support those claims. Record any remaining limitations. Return the completed one-row CSV using the supplied template, a rationale, reviewer identity/eligibility statement and a SHA-256 manifest. Do not change the prior R6 response or other candidate decisions.
