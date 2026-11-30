# T162 AGP 9.5.1 transformed-target review packet

**Review status:** Independent security review approved; authenticated owner/admin acceptance and guarded publication completed.
**Review disposition:** Eligible for AGP 9.5.1 transformed-target baseline refresh publication. This is not candidate acceptance or release approval.

## Exact target and tested tree identities

| Identity | Value |
|---|---|
| Protected `main` commit / original tree | `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` |
| Tested transformed commit / tree | `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c` |
| Transformation | Exactly one change: `gradle/libs.versions.toml`, AGP `9.4.1` → `9.5.1` |
| Transformation record digest | `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e` |
| Resolved AGP | `9.5.1`, recorded from `buildEnvironment` dependency resolution |
| Candidate under comparison | `00dfb94b8cbf41214b93302b99f5924e2cc34a38` |

The measurement represents protected `main` after the approved AGP-only transformation. It does not represent an unmodified-main build and cannot establish that the AGP upgrade itself has no coverage effect. Its purpose is to compare the candidate and target under the same AGP 9.5.1 measurement profile.

## Target capture

| Item | Value |
|---|---|
| Run ID | `04d6ab8d-d069-4144-bb62-3284fcf599ae` |
| Sealed run bundle | `D:/temp/sec065-t162-target-run-final/04d6ab8d-d069-4144-bb62-3284fcf599ae` |
| Bundle digest | `59431a0be31275f2ee679e2bdc9e4f2eafead1825ae36c5fdef14fe5b2863756` |
| Manifest digest | `e3d1c956b187403c968b0c0e9f2ffdc6c4a9f3df0d5aba1e790d2c1e4889a958` |
| Counters digest | `d9626c0ebebba83052bdafe7f4af2a1e5e2f4fe9e7d6e44d6551d4a55f3f0e41` |
| Inventory digest | `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c` |
| Trusted refresh decision digest | `b19ac2bd0da5a20838ff4db5446c30131157d03b3fb82a170ce3beac9af4beaf` |
| Trusted harness commit | `c22631751b7134df6a7fa6db407f5b296d59c6b8` |
| Device / runtime | API 35 x86_64 Android ATD emulator; JDK 21.0.10; Gradle 9.6.0; AGP 9.5.1; Kotlin 2.3.21; JaCoCo 0.8.15 |
| Workload | 219 test suites across 206 JUnit XML files; 1,347 tests passed; 0 failures, errors or skips; collection Complete |
| Trusted target-refresh decision | Eligible; policy floors Passed; publication completed and read-back verified; hosted integration Unverified |
| Owner/admin acceptance | Recorded for this run; refresh record digest `c73008a3835c559c59b33a6ebccfff350fe20fe0b74c1e6d36ccf3d5e9c16221` |
| Guarded publication | `swe/coverage-evidence`, archive commit `0c16933069315c6001cfbeddc96bbb761cbd29de`; receipt reports Published and content read-back verified |
| Published accepted-target index | `baselines/current.json` points to this run with `TransformedTargetComparison` provenance and retains prior run `0f359071-fb0d-40b3-bb14-f1e77f9076dc` |

All applicable Tier 1 and Tier 2 floors passed. Repository instruction coverage is `56.654%` against a `50%` floor. Tier 1 instruction/branch ratios: core-security `81.402% / 66.839%`; core-domain `71.325% / 71.280%`; core-data `87.948% / 77.027%`; FIDO2 `63.475% / 61.107%`. `:feature:authenticator` is `NotApplicable` under the existing analyzed-zero proof. Remaining module results and raw counters are in the sealed bundle.

The standalone transformation record used by the collector is `D:/temp/sec065-t162-target-transform-record.json` (SHA-256 `f4232cf7ecf945415472e54eed4e1eebfda23d1e9dc97c704220fbd9c320c285`). The verifier decision is `D:/temp/sec065-t162-target-assessment-final/decision.json`; its human-readable rendering is `decision.md` beside it.

The capture script printed a cleanup warning after the Gradle workload: it could not remove its temporary Android test-filter file because `run-as` reported the FIDO test package was not installed. The Gradle workload itself completed successfully, the sealed capture reports `Collection Status: Complete` and `Tests: Passed`, and the trusted verifier reports refresh eligibility. Please include this operational warning in the review disposition.

Post-capture inspection confirmed the staged filter file is absent from `/data/local/tmp`; the package-private copy is tied to the test package and `run-as` cannot inspect it after the instrumentation package is uninstalled. No temporary filter file remains at the staged device path.

## Candidate comparison status

The candidate capture was attempted with the same pinned harness and emulator, but stopped before collection. Attempt `6a1b2f09-a0a1-43e9-942e-a4064ad48bb5` failed in `tools/hdk-coverage.init.gradle` because the assessed candidate deletes the `:core:bluetooth` Gradle project while the reviewed coverage policy still configures production ownership for that module. The candidate tree is preserved. The tool must not silently omit the target module or alter the candidate to make this check pass; a validated policy for measuring a removed production module is needed before candidate capture and canonical comparison can proceed.

## Review scope and limits

The independent reviewer inspected the transformation record, sealed manifest, counters, production inventory, workload receipts, test reports, toolchain-resolution report, and trusted target-refresh decision, and confirmed that:

1. Original target commit/tree remain separately bound to live protected `main`.
2. Tested commit/tree are distinct and exactly match the one-file AGP catalog transformation.
3. The resolved Android Gradle plugin is 9.5.1, not merely declared as such.
4. All workloads completed, tests passed, and policy floors passed.
5. The comparison is understood as candidate-versus-transformed-main under AGP 9.5.1; it does not isolate the coverage effect of the AGP upgrade.

The previously accepted AGP 9.4.1 target bundle and archive history remain intact as the prior indexed run. The accepted index now points to this reviewed transformed-target measurement. The authenticated owner/admin acceptance record and guarded publisher compare-and-swap are bound to the prior index digest; publication read-back confirmed the new run, bundle digest, transformation digest, and refresh record digest. The candidate comparison remains blocked on the documented removed-module policy check; publication alone does not close T162.

Hosted integration remains waived and `Unverified`. The target capture used one API 35 x86_64 emulator profile. This packet does not establish production signing/R8, other runtime destinations, hosted execution, candidate acceptance, or release readiness.

## Reviewer record

- Reviewer / role: Antigravity (Independent Security Reviewer)
- Disposition: Approved — Eligible for AGP 9.5.1 transformed-target baseline refresh publication
- Rationale and accepted limitations: Verified run `04d6ab8d-d069-4144-bb62-3284fcf599ae` (`manifest.json` SHA-256 `e3d1c956b187403c968b0c0e9f2ffdc6c4a9f3df0d5aba1e790d2c1e4889a958`, `counters.json` SHA-256 `d9626c0ebebba83052bdafe7f4af2a1e5e2f4fe9e7d6e44d6551d4a55f3f0e41`, `inventory.json` SHA-256 `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`, `decision.json` SHA-256 `b19ac2bd0da5a20838ff4db5446c30131157d03b3fb82a170ce3beac9af4beaf`). Confirmed: (1) original target commit `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` remain separately bound to live `origin/main`; (2) tested commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / tree `8830363360905650fdf8206b1e5f30a6b8a4d62c` are distinct and differ from `main` solely by `gradle/libs.versions.toml` (`agp` `9.4.1` → `9.5.1`, `record_sha256` `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`); (3) `toolchain-resolution.txt` (`:buildEnvironment`) resolves AGP `9.5.1`; (4) collection is `Complete`, `1,347` tests passed with `0` failures/errors/skips (219 suites in `manifest.json` across 206 JUnit XML files; this corrects the packet's earlier 425-suite table typo, which the reviewer identified); and all applicable Tier 1/Tier 2 floors passed (`56.654%` repository instruction coverage); (5) the post-workload `run-as` cleanup warning is benign (AGP `connectedAndroidTest` uninstalls the test APK after execution and `/data/local/tmp` is clean). Accepted limitations: represents protected `main` under the AGP `9.5.1` comparison-only transformation (does not isolate AGP upgrade coverage effects), uses a single API 35 x86_64 emulator profile, hosted integration remains waived/`Unverified`, and this review does not establish production signing/R8, candidate acceptance, or release readiness. Owner/admin acceptance and guarded compare-and-swap publication with archive read-back have since completed, as recorded below; candidate comparison (`6a1b2f09-a0a1-43e9-942e-a4064ad48bb5`) remains blocked on the `:core:bluetooth` removed-module policy.
- Review date: 2026-11-29

## Publication record

- Owner/admin acceptance: recorded by authenticated GitHub account `octaviordz`; refresh method `OwnerReviewedAgp951TransformedTargetRefresh`.
- Published run: `04d6ab8d-d069-4144-bb62-3284fcf599ae`; archive branch `swe/coverage-evidence`; archive commit `0c16933069315c6001cfbeddc96bbb761cbd29de`.
- Guarded publisher receipt: status `Published`; retrievable and content read-back verified; bundle digest `59431a0be31275f2ee679e2bdc9e4f2eafead1825ae36c5fdef14fe5b2863756`; manifest digest `e3d1c956b187403c968b0c0e9f2ffdc6c4a9f3df0d5aba1e790d2c1e4889a958`.
- Read-back index confirms `TransformedTargetComparison` provenance, tested tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`, transformation digest `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`, and prior run `0f359071-fb0d-40b3-bb14-f1e77f9076dc`. The prior accepted baseline remains in archive history.
- T162 remains open: candidate capture `6a1b2f09-a0a1-43e9-942e-a4064ad48bb5` stopped before collection because the candidate removes `:core:bluetooth`, which is still required by the fixed coverage policy. No canonical candidate comparison has been produced.
