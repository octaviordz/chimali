# Candidate source delta — 2cf0a99

Candidate: 2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce
Tree: e31e5db2b5642527429d2e9aa5380389d98a961f
Comparison base for this delta: reviewed candidate e3ea020ad9e2610af0a0d21e9754615f0ec18751

## Security-relevant changes

- Added core/common/src/commonTest/kotlin/com/chimali/core/clipboard/ClipboardErrorTest.kt. The candidate coverage run includes its passing JUnit report. The test covers fixed messages and discarded causes for five synthetic clipboard error paths.
- Updated feature/vault/README.md to describe the 30-second best-effort cleanup behavior, ownership check, and interrupted or unobservable cleanup outcomes.
- Updated clipboard observer classification and launch scripts, plus synthetic controller checks, to omit an absent optional token and skip cleanup when a replacement is observed.

## Other tracked changes

The candidate also changes the T168 task/handoff/evidence index and its source-inventory/reconciliation records. These are included in the changed-paths artifact but do not establish application runtime behavior.

## Inventory path reconciliation

The exact candidate inventory now records the current HMAC helper and benchmark paths. The prior candidate's path mismatch is not treated as a reviewer disposition. The refreshed 348-row response template leaves every reviewer field blank for independent reassessment.

## Validation

The candidate-bound capture and canonical comparison are in the adjacent packet. All coverage gates passed for comparison: collection, tests, floors, compatibility, and regression. The result remains transformed-target comparison only, with integration Unverified and promotion ineligible.

The added test source SHA-256 is 278cfec7127728e88f501bc8d9e20cd8dcce1016f9398c269d531053b7c6feed. Its exact-candidate JUnit report is candidate-run/d7160b74-d02b-4149-8a40-a119394ddae7/reports/tests/core/common/build/test-results/testAndroidHostTest/TEST-com.chimali.core.clipboard.ClipboardErrorTest.xml (1 test, 0 failures, 0 errors, 0 skips; SHA-256 2b1c478a85eb59ad2d7705bc1c538c5a2dc4dcb7a2724c5a358c2041d2565bdb).

