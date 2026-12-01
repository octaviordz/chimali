# T168 Candidate Test-Report Attribution Addendum — 2026-12-01

## Scope and exact candidate

This addendum supplements the initial independent review without changing the candidate, original response CSV, or reviewer disposition.

- Candidate commit: `0fef38a219f01d17fe438899b45caf523c5b033f`
- Candidate tree: `eef13cad10e47524ed318f00be5c1036ead71a09`
- T162 candidate run: `54e341fc-4cf0-4ce6-846c-3cc69b20ddb1`
- Retained candidate-run manifest SHA-256: `b2485b1c1b830e8c4323ee9ae87c47bab0de31e6a521958cdadf50139195d96a`
- Retention package manifest SHA-256: `4f02540b5a90e4cd5631cf51323706d43d06786d47fbe9e4bdeb4ca5db397d21`

The trusted candidate-run manifest records the exact source commit and tree, with `tested_tree` equal to the source tree and clean preflight/postflight. The retained T162 report records 301 suites / 1,915 cases (1,910 passed, 0 failed, 0 errors, 5 skipped in non-required suites). Its manifest lists 268 XML test-report artifacts; all 268 files were present and their SHA-256 values matched the manifest.

## Crosswalk remapping

The original completed T168 CSV contains 87 references to 56 distinct linked test suite classes. Each reference now maps to exactly one report in the retained T162 candidate run. The generated mapping is `t168-candidate-test-report-attribution-map-20261201.csv`, SHA-256 `7b92f0fe62d9d09c1df38a4334531ae21fef9bcba71d250c9d2577e362c27843`. It binds each usage ID and candidate source hash to the suite class, retained report path and report digest, run ID, commit, and tree. Every mapped report digest was checked against the retained XML bytes and the candidate-run manifest.

This supplies fresh candidate-bound report provenance for the 56 linked suites that had stale `00dfb94` report links. It does not create a test for rows with no crosswalk-linked suite. The previously noted repeated parameterized display names are still present in the candidate source; the mapping preserves module/report path and suite-class identity so those names can be interpreted in context, but it does not rename them or independently establish assertion adequacy.

## Reviewer action and limits

Please reassess the report-attribution concern using the mapping and exact retained reports. Keep test assertion adequacy separate from provenance, and leave rows unresolved where assertions, runtime applicability, or heap evidence remain insufficient. Preserve the original response and disposition. This addendum does not close any review row by itself, revise the 343 unresolved outcomes, or establish device, heap, production signing/R8, or release acceptance.
