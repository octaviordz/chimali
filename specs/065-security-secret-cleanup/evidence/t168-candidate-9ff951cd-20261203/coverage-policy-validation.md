# Coverage-policy validation record

- Command: pwsh -NoProfile -File tools/coverage/test-policy.ps1
- Harness: 72d7c2a363a380a006cbf4a086602cdb9892bfe6 / tree 324b3a72d6701e425d8b827b458e393de64abfd4; clean at candidate capture.
- Result: 580 passed, 0 failed; process exit code 0.
- Full output: coverage-policy-tests.log.

Relevant passing cases include transformed provenance alteration rejection (target-transformation fixtures), transformed evidence rejection from ordinary promotion (PROMO_006 and PUBLISH_015), valid transformed comparison with removal (TRUSTED_COMP_009), unproven module omission rejection (SCHEMA_033), unrelated missing host task rejection even when a removal proof is supplied (SCHEMA_034), removal-profile normalization rejection (TRUSTED_COMP_012), and unauthorized removed-module rejection (TRUSTED_COMP_013). These checks retain fail-closed behavior for missing, unmapped, altered, or unrelated modules.
