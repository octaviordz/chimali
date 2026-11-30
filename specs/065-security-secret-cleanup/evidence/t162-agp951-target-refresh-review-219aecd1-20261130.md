# T162 AGP 9.5.1 target refresh review

> **Superseded:** This bundle used harness `f46d68a5c7da921dea65cf9dbd0a5efac7b61735`. The removal-proof contract was tightened afterward to bind both original and tested target identities. Review the final-harness run and packet in [t162-agp951-target-refresh-review-7b32f9c7-20261130.md](t162-agp951-target-refresh-review-7b32f9c7-20261130.md).

## Review request

Please independently review this exact target-baseline refresh before publication. Record your disposition in **Reviewer record** below, including any findings and accepted limitations. This packet supersedes the prior refresh packet for run `04d6ab8d-d069-4144-bb62-3284fcf599ae`; the earlier accepted baseline remains intact until guarded publication succeeds.

## Candidate for review

- Repository: `octaviordz/Chimali`
- Target run: `219aecd1-70af-4175-ba06-57bb3f9189e3`
- Immutable run bundle: `D:\temp\sec065-t162-target-run-refresh-2\219aecd1-70af-4175-ba06-57bb3f9189e3`
- Bundle SHA-256: `50da81abd38126ea65a1ac7eabe42c319997b60dad6f91f7103bdee8c706c1b3`
- Manifest SHA-256: `45be75536a7030f9a66860e7499566e7ab7680ac20335345b36b2a1fa6f6d030`
- Inventory SHA-256: `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`
- Counters SHA-256: `fe0b359b4ef63dac0bc0747899a3b67d5b09c111d0083c698a83f359dceb1465`
- Trusted verifier decision: `D:\temp\sec065-t162-target-assessment-refresh-2\decision.json`
- Decision SHA-256: `efaaa72c47405494a7a5db28a40b790c3930b651c5dae1a7cbdb7a0a47707895`
- Decision report: `D:\temp\sec065-t162-target-assessment-refresh-2\decision.md`
- Trusted harness commit/tree: `f46d68a5c7da921dea65cf9dbd0a5efac7b61735` / `53d8ac7932d41d28a61e1f430271c0db30bb46ee` (clean checkout)
- Measurement fingerprint: `439a176a9d5eb3467bfe06d36b804a11f2e148633b72d9ff126cc01d4224808d`

## Identity and transformation

- Protected `main` original target: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Tested target: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`.
- Transformation: one version-catalog entry in `gradle/libs.versions.toml`, AGP `9.4.1` → `9.5.1`; record SHA-256 `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`.
- The run resolved AGP `9.5.1` in `toolchain-resolution.txt`. This is a comparison-only transformed target and does not represent an unmodified build of `main` or isolate coverage effects caused by the AGP upgrade.

## Results

- Collection: **Complete**.
- Test suites: **219**; tests executed and passed: **1,347**; failures: **0**; errors: **0**; skipped: **0**.
- Policy floors: **Passed**. All applicable module floors passed; repository instructions were `75,384 / 133,061` (**56.654%**, floor 50%).
- Repository branch counters: `4,692 / 8,024`.
- `:core:bluetooth` remains in the protected target and published target inventory: 7 retained classes; instructions `304 / 365`; branches `12 / 21`. It is eligible for explicit removal treatment only on the candidate side, after this refreshed target is accepted and published.
- Trusted verifier reports target refresh **Eligible** and `baseline_refresh_ready: true`. Overall decision is not a general pass because publication remains pending and hosted integration remains Unverified; those are not hidden or represented as passed.

## Current published baseline and guarded next step

The current archive index is still run `04d6ab8d-d069-4144-bb62-3284fcf599ae` with bundle digest `59431a0be31275f2ee679e2bdc9e4f2eafead1825ae36c5fdef14fe5b2863756`. Its target commit/tree match the identities above and its inventory digest is identical, but this new policy/harness measurement has a different counters digest. It must not be used as the canonical candidate baseline until the new target review and authenticated owner/admin guarded publication/read-back complete.

## Limitations for reviewer consideration

- One API 35 x86_64 Android emulator profile (`emulator-5554`) was used.
- Hosted integration remains waived and Unverified.
- This does not establish production signing/R8, other OEM/runtime destinations, candidate acceptance, or release readiness.
- The target was measured with a documented AGP-only version-catalog transformation; coverage differences cannot be attributed solely to the candidate.
- A post-workload `run-as` cleanup warning was recorded; the run still completed, tests passed, and the evidence is retained for reviewer inspection.
- The new policy explicitly excludes diagnostic/audit-only Android test source sets from production inventory. Review the policy and trusted harness change alongside the bundle; unknown source roots remain fail-closed.

## Reviewer record

- Reviewer / role: **Pending**
- Disposition: **Pending**
- Review date: **Pending**
- Rationale, findings, and accepted limitations: **Pending**

## Publication record

- Authenticated repository owner/admin acceptance: **Pending**
- Guarded publisher receipt and archive read-back: **Pending**
- Published run and bundle digest: **Pending**
- The earlier accepted run remains preserved until these steps succeed.
