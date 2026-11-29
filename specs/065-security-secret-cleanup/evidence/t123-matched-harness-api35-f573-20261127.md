# T123 matched-harness coverage recapture — candidate f573d64 — 2026-11-27

## Scope and disposition

This record covers assessed candidate f573d64e71396d08019965ea75256dd21d4b6e58 / tree baa7be5e885e651f37d584e145bf5c5879d32ce8 against accepted target fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2 on API 35 x86_64 Android ATD emulator emulator-5554.

Both capture bundles are complete and required workloads passed. The candidate meets current coverage floors. T123 remains unchecked because:
1. The current trusted accepted baseline is incompatible with this measurement profile.
2. A fresh target capture cannot be accepted as a refreshed baseline under current policy: four Tier 2 floors fail.
3. Although the candidate and fresh target use the same harness commit, their measurement fingerprints differ because target runtime inventory includes the historical :core:bluetooth compiler and host-test tasks that the candidate deleted.

The accepted index was not modified. No incompatible comparison result is treated as a regression finding. Hosted execution remains waived and Unverified.

## Harness changes and validation

Harness checkout: D:\temp\chimali-t123-removed-module, branch codex/t123-removed-module-scope, commit b3a08aba03a4d55397a34740f29cd8323e305086.

This isolated tooling-only branch includes:
- Explicit comparison-only treatment and source-deletion proof for historical :core:bluetooth.
- Runtime task validation that accounts for comparison-only modules on same-revision target captures.
- Creation of one exact target/source changed-path receipt before APK preparation, reused for both APK preparation and measured workload. This was needed because the structural-scope guard runs during both Gradle invocations.
- A previous capture fix that passes comparison-only runtime scope into capture-completeness validation.

Validation:
- tools/coverage/test-policy.ps1: 543 passed, 0 failed.
- Repository pre-commit local CI checks passed before the final harness commit.
- Commits are local only; no push was performed.

The remaining fingerprint mismatch is a separate harness design gap: the fingerprint includes per-task compiler/test runtime records. The fresh target has three extra task identities solely because it retains the removed module. Runtime identity validation independently checks each task against configured runtime policy, so hashing task names into the cross-scope compatibility fingerprint prevents valid structural comparisons.

## Candidate capture

- Run: 26562380-c54f-430b-8abd-e4f0e2b0cb8b
- Bundle: D:\temp\sec065-t123-candidate-refresh-20261127\26562380-c54f-430b-8abd-e4f0e2b0cb8b
- Purpose: Candidate
- Device: Android ATD x86_64, API 35, emulator-5554
- Collection: Complete
- Required tests: 1,892 / 1,892 passed across 296 suites; 0 failures, 0 errors
- Floors: Passed
- Repository instruction coverage: 106,088 covered / 50,464 missed (67.765%)
- Measurement fingerprint: 45582b07eab6db30f0e733bf4c6130bb625c81c46913b72c7576204bdc12bd1e
- Harness revision: b3a08aba03a4d55397a34740f29cd8323e305086
- Bundle digest: b14e844a54c1156cb5e7a404f6dd46a5a72a838b562a5e35dc23ba251f1439b8
- manifest.json SHA-256: edb3861bbd655c4ed277ebf6c2db57e8f9ac996d0ac969a9c1d4da664132f896
- counters.json SHA-256: 6b8e433a9030a3ad7f5cc0431b860fe83b571347980c653e0c13dd5da9f4e8f8
- inventory.json SHA-256: 95fa95d75100679bb822368c7e91b76e2ff84f100243d45dd0bf685149b15fab
- Verification decision SHA-256: 43d13585d345e249166af7d2c47665fc61a729d2b1e5fcbb7db6258df16c2a1c

Exact capture invocation:

    $env:GRADLE_USER_HOME='D:\octav\source\repos\.worktrees\chimali\ofrenda\.tmp\coverage-target-gradle-home'
    & 'D:\temp\chimali-t123-removed-module\tools\coverage\capture.ps1' -RepositoryRoot 'D:\temp\chimali-sec065-candidate-70' -SourceRevision 'f573d64e71396d08019965ea75256dd21d4b6e58' -Purpose Candidate -TargetRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' -HarnessRoot 'D:\temp\chimali-t123-removed-module' -DeviceSerial 'emulator-5554' -OutputRoot 'D:\temp\sec065-t123-candidate-refresh-20261127'

Verification against the exact accepted baseline used:
- Index: D:\octav\coverage-local-validation\baselines\current.json
- Accepted bundle: D:\octav\coverage-local-validation\t131-commit-07e7099\target-runs\0251dac6-c603-4de9-ad19-e0784460e8ec
- Accepted run: 0251dac6-c603-4de9-ad19-e0784460e8ec
- Accepted bundle digest (index-bound): b02174bb8af2cf7c4805f2da404a19c974ef7a4e6df757dab4c4096e929289f9

The authoritative verifier returned floors=Passed, comparison_compatibility=Incompatible, regression=Failed. It reported accepted-baseline fingerprint and harness-digest mismatches, incomplete JVM task inventory, differing module/workload exclusions, and lower core-domain branch and core-data instruction/branch ratios. Those ratio changes are not valid regression findings because compatibility failed.

Exact verification invocation:

    & 'D:\temp\chimali-t123-removed-module\tools\coverage\verify.ps1' -RunBundle 'D:\temp\sec065-t123-candidate-refresh-20261127\26562380-c54f-430b-8abd-e4f0e2b0cb8b' -ComparisonBundle 'D:\octav\coverage-local-validation\t131-commit-07e7099\target-runs\0251dac6-c603-4de9-ad19-e0784460e8ec' -AcceptedBaselineIndexPath 'D:\octav\coverage-local-validation\baselines\current.json' -PolicyPath 'D:\temp\chimali-t123-removed-module\tools\coverage\policy.json' -ChangedPathsFile 'D:\temp\sec065-t123-candidate-refresh-20261127\26562380-c54f-430b-8abd-e4f0e2b0cb8b\changed-paths.txt' -OutputDirectory 'D:\temp\sec065-t123-candidate-refresh-20261127\assessments\26562380-canonical-index'

## Same-tree target capture and refresh decision

- Run: 7ad17bee-2a70-4cdc-b63f-d01004119b8d
- Bundle: D:\temp\sec065-t123-target-refresh-20261127\7ad17bee-2a70-4cdc-b63f-d01004119b8d
- Purpose: Comparison; source and target both equal fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2
- Device and harness revision: same API 35 ATD / emulator-5554; harness b3a08aba03a4d55397a34740f29cd8323e305086
- Collection: Complete
- Required tests: 1,269 / 1,269 passed across 202 suites; 0 failures, 0 errors
- Repository instruction coverage: 74,125 covered / 58,792 missed (55.768%)
- Measurement fingerprint: 2b8059078aea56aff0ba1a57b1739b42fb722cc397369a66d70e6054af3720fc
- Bundle digest: 731d098271600d2d18166854f3fbefc3bec136e8982aa5dacba65835c7bda12d
- manifest.json SHA-256: b56e25a347fdb421b68256de0d6888012da289f11d4fb2e79d751f70a598ede5
- counters.json SHA-256: 49e810def389b4e57da143d4ac724ec90793008cfc5fd655b534fb42a9e8e9f6
- inventory.json SHA-256: cbb1e98225dca05407043cd3a855b596a1bd5102369e67393e22f87b6190a6f4
- Target-refresh decision SHA-256: 6bcf01e844189d6038c4628d166d55726dfe639daad172b9eb1530ffb72042ca

The target-refresh verifier returned Failed. Below-floor Tier 2 modules:
- :core:bluetooth: 0% (0/365 instructions covered)
- :core:ui: 0% (0/46)
- :feature:onboarding: 16.417% (263/1,602)
- :feature:settings: 0% (0/474)

It also reported that an empty same-revision changed-path set could not be passed to the affected-Tier-2 owner resolver. This is not evidence of product coverage failure, but remains in the exact verifier decision. The accepted target/index were not replaced.

Exact capture invocation:

    $env:GRADLE_USER_HOME='D:\octav\source\repos\.worktrees\chimali\ofrenda\.tmp\coverage-target-gradle-home'
    & 'D:\temp\chimali-t123-removed-module\tools\coverage\capture.ps1' -RepositoryRoot 'D:\temp\chimali-t123-target-fa93-f573' -SourceRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' -Purpose Comparison -TargetRevision 'fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2' -HarnessRoot 'D:\temp\chimali-t123-removed-module' -DeviceSerial 'emulator-5554' -OutputRoot 'D:\temp\sec065-t123-target-refresh-20261127'

Exact target-refresh assessment invocation:

    & 'D:\temp\chimali-t123-removed-module\tools\coverage\verify.ps1' -RunBundle 'D:\temp\sec065-t123-target-refresh-20261127\7ad17bee-2a70-4cdc-b63f-d01004119b8d' -PolicyPath 'D:\temp\chimali-t123-removed-module\tools\coverage\policy.json' -TargetBaselineRefresh -OutputDirectory 'D:\temp\sec065-t123-target-refresh-20261127\assessments\7ad17bee-2a70-4cdc-b63f-d01004119b8d'

## Compatibility diagnosis and next step

Test-TrustedComparisonManifest was run directly for the complete target/candidate pair. Its only returned error was: Baseline and candidate measurement compatibility fingerprints differ. Both runs used the same policy, device profile, toolchain version fields, required harness digests and harness commit. Direct task-inventory comparison found the only extra target runtime records were:
- :core:bluetooth:compileReleaseJavaWithJavac
- :core:bluetooth:compileReleaseKotlin
- :core:bluetooth:testDebugUnitTest

This is expected source-scope variation, but the current fingerprint serializes those module-specific task records as part of runtime identity. Runtime identity validation independently checks each task against configured runtime policy, so hashing task names into the cross-scope compatibility fingerprint prevents valid structural comparisons.

A reviewed harness update should fingerprint runtime properties independently of per-module task inventory; exact module/task coverage remains enforced by runtime inventory validation. The resulting target/candidate pair must then be recaptured if a compatible comparison is still desired.

That fingerprint correction will not by itself make the target refresh eligible: the target has four current Tier 2 floor failures. A policy owner must decide how the already-accepted historical target is treated under newer floors (for example, explicit approved grandfathering or a different accepted target/profile). Do not lower floors, fabricate acceptance, or mutate baselines/current.json without a reviewed owner disposition and the established promotion flow.

The existing hosted-runner waiver remains active. No hosted run was attempted. T123 remains unchecked.

