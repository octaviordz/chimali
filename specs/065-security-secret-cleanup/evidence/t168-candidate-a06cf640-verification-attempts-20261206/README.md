# Verification Attempts (Retained for Audit)

Two early assessments are retained here as non-authoritative attempts:

- `candidate-policy-without-trusted-mode/decision.json` was produced by invoking the candidate checkout verifier/policy. It failed closed because that policy did not match the pinned harness bindings.
- `trusted-harness-without-comparison-only-switch/decision.json` was produced by the pinned harness but omitted its explicit `-ComparisonOnlyTransformedTarget` switch. It therefore rejected the transformed baseline as intended.

Neither file is the candidate comparison result. The authoritative decision is `../t168-candidate-a06cf640-20261206/canonical-comparison/decision.json`, created by the pinned clean harness with the exact switch and reviewed target read-back. It reports Compatible / Passed with no unmet reasons, while promotion remains false and integration remains Unverified.
