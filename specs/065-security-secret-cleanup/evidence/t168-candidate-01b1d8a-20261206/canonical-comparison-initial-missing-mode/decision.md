# Coverage Verification Decision

- **Run ID**: ed64c21a-7130-4c12-af91-1b949e1b8076
- **Manifest Digest**: daf29dd17f65208bc77ba297ace4a8da4bb33d00cd3b610a1b06903dc55f272b
- **Policy**: chimali-coverage-v1
- **Evaluated**: 2026-12-06T05:12:44Z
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

