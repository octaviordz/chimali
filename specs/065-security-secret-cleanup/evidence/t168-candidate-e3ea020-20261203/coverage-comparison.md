# Candidate coverage capture and canonical comparison — 2026-12-03

## Bound identities

- Candidate source commit: `e3ea020ad9e2610af0a0d21e9754615f0ec18751`
- Candidate source tree: `53b4aa7e157181780fe75cd285e9dd16c8838448`
- Capture run: `67bfde68-3c5e-452c-a589-81780c0183b6`
- Purpose: `Candidate`
- Published target commit: `f1fd56baf8641cea99edc7fafa8725fdda21044c`
- Live `origin/main` checked before comparison: `f1fd56baf8641cea99edc7fafa8725fdda21044c`
- Published transformed comparison baseline: run `5826020c-430c-4dc2-82cd-3bee8014a5ae`, bundle digest `23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f`
- Baseline provenance: `TransformedTargetComparison`; original target tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; tested commit/tree `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c`; AGP `9.5.1`.
- Removed-module proof: candidate-bound to the above target and e3; `:core:bluetooth` is recorded as `RemovedFromCandidate`. The target counters remain intact and the candidate repository aggregate is calculated from remaining code.

## Capture result

The pinned trusted harness captured 303 suites and 1,936 tests: collection `Complete`, tests `Passed`, zero failures, zero errors, and four skips. The only skip-bearing suite was the optional `com.chimali.LeakCanaryMnemonicOwnerTest` suite (`required=false`; four of five cases skipped), so no required suite was skipped. The run manifest records the exact toolchain, device, suite inventory, reports, and hashes.

## Canonical decision

The trusted verifier was run with the published `current.json` baseline index, its exact archived bundle, the candidate changed-paths file, and `-ComparisonOnlyTransformedTarget`:

- Collection: `Complete`
- Tests: `Passed`
- Coverage floors: `Passed`
- Comparison compatibility: `Compatible`
- Regression: `Passed`
- Repository instruction coverage: `68.288%` (50% floor passed)
- Tier 1 instruction / branch: `:core:security` 83.221% / 66.912%; `:core:domain` 79.470% / 73.981%; `:core:data` 89.823% / 80.952%; `:feature:fido2` 77.652% / 66.093%; `:feature:authenticator` verified zero-scope.
- Tier 2 instruction floors: all applicable modules passed; `:feature:editor` is verified zero-scope.
- Canonical comparison result: `Passed`; no regression reasons were reported.

This is comparison-only evidence. `promotion_eligible=false`, `overall_passed=false` by design for this decision type; integration is `Unverified` and publication remains `Pending`. It is not integration acceptance, a production signing/R8 result, or release readiness.

The capture process reported a post-run `run-as` cleanup warning (`unknown package: com.chimali.fido2.test`) for its temporary test-filter file. The collector still recorded the run as complete and the verifier independently passed the exact bundle. The warning and cleanup limitation are retained rather than treated as a test failure.

## Reproduction artifacts

- `candidate-run/67bfde68-3c5e-452c-a589-81780c0183b6/` — complete immutable capture bundle, including raw execution data, counters, reports, inventories, manifest, and removed-module proof.
- `canonical-comparison/decision.json` and `.md` — immutable trusted verifier output.
- `canonical-comparison/accepted-baseline-resolution.json` — resolver output binding the comparison to the accepted transformed target baseline.

The accepted target bundle and baseline index remain in `../t162-retained-candidate-54e341fc-20261201/published-baseline/`; this packet does not rewrite them.

## Exact-candidate clipboard lifecycle supplement

The companion `clipboard-process-termination-api29-api35-20261203/` supplement records six synthetic clipboard observations from the exact e3 source. The scheduled attempt passed on both API 29 and API 35 while the target remained available. After ordinary background process termination, the synthetic marker remained beyond the 30-second scheduled deadline on both devices (`Observed`, not a cleanup pass). Force-stop runs found the marker but have no app terminal outcome (`Unverified`). The independent observer then ownership-checked and cleared only each synthetic marker; all four marker-match runs were verified absent afterward. Both isolated APKs were removed from both devices after capture and package absence was verified.

The clipboard receipts are supplemental runtime evidence only. They do not change the canonical coverage decision, the comparison-only restriction, or the reviewer-owned crosswalk. The reviewer must determine the evidence's applicability to each relevant row; no reviewer disposition is authored here.
