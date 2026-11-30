# T162 AGP 9.5.1 target refresh review

> **Superseded:** Two additional negative cases were added for tampered original-target and candidate commits, and the target was recaptured with the final pinned harness. Review [t162-agp951-target-refresh-review-f3bdf59b-20261130.md](t162-agp951-target-refresh-review-f3bdf59b-20261130.md).

## Review request

Please independently review this exact target-baseline refresh before publication. Record your disposition, findings, and accepted limitations in **Reviewer record** below. This packet supersedes the pending review packet for run `219aecd1-70af-4175-ba06-57bb3f9189e3`; that earlier run is preserved but was captured before the final V2 removed-module proof contract was pinned.

## Candidate for review

- Repository: `octaviordz/Chimali`
- Target run: `f3bdf59b-84be-4923-9820-7fbf27e4349e`
- Immutable run bundle: `D:\temp\sec065-t162-target-run-refresh-4\f3bdf59b-84be-4923-9820-7fbf27e4349e`
- Bundle SHA-256: `1358bc3e150f75fedf6c4d4bf991906392d7ab286d75e28ef1379aa428e4fe49`
- Manifest SHA-256: `4eeb04c5fbb366b87cfbf370bee89c2d38ef9acac1bf9a201997200c201a0801`
- Inventory SHA-256: `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`
- Counters SHA-256: `8492c523b2cc4d51e74c3311a9d8aa06b941b06fe8cf807cd8bfcc7c7218930b`
- Trusted verifier decision: `D:\temp\sec065-t162-target-assessment-refresh-4\decision.json`
- Decision SHA-256: `aeefae3a8c11fc890082c19010141333e64f4128f8e8154ca80402837de566e3`
- Decision report: `D:\temp\sec065-t162-target-assessment-refresh-4\decision.md`
- Trusted harness commit/tree: `29d9ed3020523c1b41de05ca705e04f9f5a17f5b` / `f9961735b291bdfed34dc26b51777956fe0cc98e` (clean checkout)
- Measurement fingerprint: `5a8a7c026aa8edd43b72e7e33eb0b91eca5a92a8f78a4368e1ce284eefa9a834`

## Identity and transformation

- Protected `main` original target: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Tested target: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`.
- Transformation: one version-catalog entry in `gradle/libs.versions.toml`, AGP `9.4.1` → `9.5.1`; record SHA-256 `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`.
- The run resolved AGP `9.5.1` in `toolchain-resolution.txt`. This is a comparison-only transformed target, not an unmodified build of `main`; it does not isolate coverage effects caused by the AGP upgrade.

## Results

- Collection: **Complete**.
- Test suites: **219**; executed/passed: **1,347 / 1,347**; failures: **0**; errors: **0**; skipped: **0**.
- Policy floors: **Passed**. Repository instructions: `75,384 / 133,061` (**56.654%**, floor 50%); repository branches: `4,692 / 8,024`. All applicable module floors passed.
- `:core:bluetooth` remains in the protected target and published target inventory: 7 retained classes; instructions `304 / 365`; branches `12 / 21`. These original target measurements will remain intact if the candidate removes the module.
- Trusted verifier decision: target refresh **Eligible**, `baseline_refresh_ready: true`. General overall result is not a pass because publication is pending and hosted integration remains Unverified.

## Changed trusted method

The final trusted harness includes a V2 removal proof contract. It binds original target commit/tree, tested transformed-target commit/tree, candidate commit/tree, and exact target inventory and counters digests. It requires an approved `:core:bluetooth` removal disposition and candidate project/source absence; no proof or a mismatched/incomplete proof remains fail-closed. Policy tests passed **564/564**, including legitimate removal, accidental omission, legacy/tampered proof rejection (including original-target and candidate commit tampering), preserved target counts, aggregation from remaining candidate modules, floor/regression decisions, and rejection of transformed evidence from ordinary promotion. Harness commit `29d9ed3020523c1b41de05ca705e04f9f5a17f5b` is clean and is the exact harness used for this run.

## Current accepted baseline and publication gate

The current archive index remains run `04d6ab8d-d069-4144-bb62-3284fcf599ae`, bundle digest `59431a0be31275f2ee679e2bdc9e4f2eafead1825ae36c5fdef14fe5b2863756`. It matches the original target commit/tree and inventory digest, but was captured with an earlier policy/harness fingerprint and a different counters digest. Do not use it for the canonical candidate comparison. This run requires independent review, authenticated owner/admin acceptance, guarded compare-and-swap publication, and archive read-back before candidate capture and comparison.

## Limitations for reviewer consideration

- One API 35 x86_64 Android emulator profile (`emulator-5554`) was used.
- Hosted integration remains waived and Unverified.
- This does not establish production signing/R8, other OEM/runtime destinations, candidate acceptance, or release readiness.
- The target was measured with a documented AGP-only version-catalog transformation; observed coverage cannot be attributed solely to the candidate.
- A post-workload Android `run-as` cleanup warning was recorded (`com.chimali.fido2.test` was no longer installed); the Gradle workload completed, tests passed, and the evidence is retained for inspection.
- The policy explicitly excludes diagnostic/audit-only Android test source sets from production inventory. Unknown source roots remain fail-closed.

## Reviewer record

- Reviewer / role: **Pending**
- Disposition: **Pending**
- Review date: **Pending**
- Rationale, findings, and accepted limitations: **Pending**

## Publication record

- Authenticated repository owner/admin acceptance: **Pending**
- Guarded publisher receipt and archive read-back: **Pending**
- Published run and bundle digest: **Pending**
- Earlier accepted run remains preserved until the guarded refresh succeeds.
