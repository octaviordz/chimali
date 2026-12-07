# T168 candidate capture and canonical comparison — f7c404d

**Candidate:** `f7c404d2823d54c2d300046e2707d1c52d7d87f6` / tree `2be8a74e4a7dbdae4968900ff8869a16e7154842`  
**Run:** `5630134f-5f2c-478c-801e-b3d4975b0433`  
**Status:** Candidate capture and comparison passed; T168 remains open for independent security review.

## Exact identities

- Protected `origin/main` was checked before capture and after comparison; it remained `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Accepted target: published run `5826020c-430c-4dc2-82cd-3bee8014a5ae`. It binds original main `f1fd56baf8641cea99edc7fafa8725fdda21044c` and the reviewed AGP 9.5.1 tested commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`. The transformed-target provenance is explicitly comparison-only.
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`. Capture script SHA-256 `4fd19a5a9afc2dab6fa6bd2e819f1772cf53ec8014c7855b10236c3467f9a6ca`; verifier SHA-256 `409b293719ba020421b71f3c58fdda80eb9b4f01990f7c1a42dc14c28a9d7db7`.
- Device: API 35 x86_64 Android ATD `emulator-5554`.

## Capture results

- Collection: **Complete**; tests: **Passed**. The manifest lists 301 suites / 1,932 tests: 1,928 passed, 0 failed, 0 errors and 4 skipped. All 291 required suites passed; the skips are in optional suites.
- Floors: **Passed**. Candidate repository instruction aggregate is 106,813 covered / 156,576 total (**68.218%**), above the 50% floor.
- Run bundle digest: `2876169c119fe796e4a79583648f0125cfd45801d8717bd38d9313b712cfcfe6`.
- Manifest SHA-256: `c77558c3a9d8c5088c920e2859fbfb6922e33c032852bb858ac7407863e385ab`.
- Counters SHA-256: `5bd91c01a29f208bca1f6f196b2e137743d70e4c478b31219cff259acd81a7c9`.
- Production inventory SHA-256: `7238e5310f127571c9d1b7791531c575547c630dbe7b7ef0ccf7b5c68f92610d`.
- Sealed removed-module proof SHA-256: `e18bdb27f5bb9672b30110128b2bad8e32274f6656bfe11c654c09b8466fcb5c`.
- The V2 proof binds the exact candidate commit/tree and published target inventory/counters. Target `:core:bluetooth` counts remain 304/365 instructions and 12/21 branches across 7 retained classes. The module is absent from the candidate, and its instruction/branch counts are excluded only from candidate aggregate calculation.

## Canonical comparison result

The accepted baseline resolver succeeded in explicit `TransformedTargetComparison` mode against the published current index and exact target run. The pinned verifier returned:

- Collection **Complete**; tests **Passed**; coverage floors **Passed**.
- Comparison compatibility **Compatible**; regression **Passed**; `comparison_result=Passed`.
- `promotion_eligible=false`; integration **Unverified**; `overall_passed=false` because this result is not integration acceptance.

Decision manifest digest: `c77558c3a9d8c5088c920e2859fbfb6922e33c032852bb858ac7407863e385ab`. Decision JSON SHA-256: `9d1237f85ae9223dcafce18ce12a6d3959a367047837f43c81e9b048605e8361`.

## Warning and limits

The capture workload completed, but afterward the runner reported: `Could not remove the temporary Android test-filter file: adb preflight command failed (1): run-as: unknown package: com.chimali.fido2.test`. A post-run device check confirmed the run-specific staged file under `/data/local/tmp` is absent. The test package is no longer installed, so the app-private copy could not be read back and its cleanup remains **Unverified**. See `cleanup-observation-after-capture.md`. This did not change the completed collection or comparison decision.

This comparison uses one API 35 emulator profile and a target transformed from main by the reviewed one-file AGP 9.4.1 → 9.5.1 change. It is not an unmodified-main build, integration promotion, production R8/signing result, broad OEM/runtime result, or release approval. The independent candidate-wide 347-row security review has not been recorded. G.H.'s addendum for candidate 15473c6 is not a disposition for this candidate. T168 remains open until an independent reviewer records the f7c404d-specific assessment and accepted limitations.

## Reproduction

The full sealed candidate bundle, verifier decision, baseline-resolution receipt, candidate inventory, removed-module proof and blank reviewer worklist are retained in this directory. The packet-local `reproduction-command.ps1` was replayed successfully; its decision is retained in `assessment-reproduction/`. To reproduce the comparison, invoke the pinned harness verifier against `candidate-run/5630134f-5f2c-478c-801e-b3d4975b0433` with the published target bundle under `../t162-retained-candidate-54e341fc-20261201/published-baseline/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae`, accepted index `../t162-retained-candidate-54e341fc-20261201/published-baseline/baselines/current.json`, candidate changed paths, and `-ComparisonOnlyTransformedTarget`. The exact invocation is preserved in `reproduction-command.ps1`.

