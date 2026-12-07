# Coverage Verification Decision

- **Run ID**: 4fb9a9c4-3022-42bf-a643-c39ee818afc4
- **Manifest Digest**: a62bfc296473572a85e00b215672fcae6b13ef81e310b12b1cfafb7ca7f06694
- **Policy**: chimali-coverage-v1
- **Evaluated**: 2026-12-06T23:40:13Z
- **Overall Result**: ✗ FAIL
- **Decision Type**: CandidateIntegration
- **Target Refresh Eligibility**: NotApplicable
- **Comparison Result**: NotApplicable
- **Promotion Eligible**: False

## Decisions
| Dimension | Status |
| --- | --- |
| Collection | Complete |
| Tests | Passed |
| Floors | Passed |
| Compatibility | Incompatible |
| Regression | Failed |
| Publication | Pending |
| Integration | Failed |

## Module Results
- **:core:security** (Tier 1): Passed
- **:core:domain** (Tier 1): Passed
- **:core:data** (Tier 1): Passed
- **:feature:fido2** (Tier 1): Passed
- **:feature:authenticator** (Tier 1): Passed
- **:app** (Tier 2): Passed
- **:core:common** (Tier 2): Passed
- **:core:database** (Tier 2): Passed
- **:core:ui** (Tier 2): Passed
- **:feature:editor** (Tier 2): Passed
- **:feature:onboarding** (Tier 2): Passed
- **:feature:settings** (Tier 2): Passed
- **:feature:vault** (Tier 2): Passed


## Unmet Reasons
- Transformed target baseline requires explicit comparison-only mode
- Transformed comparison baseline does not bind the exact original target, tested tree, accepted run, AGP, and refresh provenance

