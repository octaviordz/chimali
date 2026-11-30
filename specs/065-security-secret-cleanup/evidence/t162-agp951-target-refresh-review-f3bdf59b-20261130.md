# T162 AGP 9.5.1 target refresh review

## Review request

Please independently review this exact target-baseline refresh before publication. Record your disposition, findings, and accepted limitations in **Reviewer record** below. Prior refresh captures remain preserved; this is the final-harness run and supersedes the previous pending packets.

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
- `toolchain-resolution.txt` confirms actual AGP `9.5.1` resolution. This is a comparison-only transformed target, not an unmodified build of `main`; it does not isolate coverage effects caused by the AGP upgrade.

## Results

- Collection: **Complete**.
- Test suites: **219**; executed/passed: **1,347 / 1,347**; failures: **0**; errors: **0**; skipped: **0**.
- Policy floors: **Passed**. Repository instructions: `75,384 / 133,061` (**56.654%**, floor 50%); repository branches: `4,692 / 8,024`. All applicable module floors passed.
- `:core:bluetooth` remains in the protected target and target inventory: 7 retained classes; instructions `304 / 365`; branches `12 / 21`. These original target measurements will remain intact if the candidate removes the module.
- Trusted verifier decision: target refresh **Eligible**, `baseline_refresh_ready: true`. General overall result is not a pass because publication remains pending and hosted integration remains Unverified.

## Changed trusted method

The final trusted harness includes a V2 removed-module proof contract. It binds the original target commit/tree, tested transformed-target commit/tree, candidate commit/tree, and exact target inventory/counter digests. It requires an explicit `:core:bluetooth` removal disposition and candidate project/source absence; missing, legacy, altered, or incomplete proof remains fail-closed. Policy tests passed **564/564**, including legitimate removal, accidental omission, tampered original-target/candidate identities, altered inventory/counters, preserved target counts, candidate aggregate from remaining modules, floor/regression decisions, and rejection of transformed evidence from ordinary promotion. The exact clean harness used for this run is commit `29d9ed3020523c1b41de05ca705e04f9f5a17f5b`.

## Current accepted baseline and publication gate

The archive index still points to run `04d6ab8d-d069-4144-bb62-3284fcf599ae`, bundle digest `59431a0be31275f2ee679e2bdc9e4f2eafead1825ae36c5fdef14fe5b2863756`. That baseline and history remain preserved. Although its original target and inventory match, its policy/harness fingerprint and counters digest differ. Do not use it for this canonical candidate comparison. This refreshed run needs independent review, authenticated owner/admin acceptance, guarded compare-and-swap publication, and archive read-back before candidate capture/comparison.

## Limitations for reviewer consideration

- One API 35 x86_64 Android emulator profile (`emulator-5554`) was used.
- Hosted integration remains waived and Unverified.
- This does not establish production signing/R8, other OEM/runtime destinations, candidate acceptance, or release readiness.
- The target used a documented AGP-only version-catalog transformation; observed coverage cannot be attributed solely to the candidate.
- A post-workload Android `run-as` cleanup warning was recorded because `com.chimali.fido2.test` was no longer installed; the Gradle workload completed, tests passed, and evidence is retained.
- The policy explicitly excludes diagnostic/audit-only Android test source sets from production inventory. Unknown source roots remain fail-closed.

## Reviewer record

- Reviewer / role: Antigravity (Independent Security Reviewer)
- Disposition: Approved — Eligible for AGP 9.5.1 transformed-target baseline refresh publication
- Review date: 2026-11-29
- Rationale, findings, and accepted limitations: Verified run `f3bdf59b-84be-4923-9820-7fbf27e4349e` against the immutable bundle (`D:\temp\sec065-t162-target-run-refresh-4\f3bdf59b-84be-4923-9820-7fbf27e4349e`), trusted harness commit `29d9ed3020523c1b41de05ca705e04f9f5a17f5b` (tree `f9961735b291bdfed34dc26b51777956fe0cc98e`, `clean: true`), and verifier decision `D:\temp\sec065-t162-target-assessment-refresh-4\decision.json`. Findings: (1) `manifest.json` (`4eeb04c5fbb366b87cfbf370bee89c2d38ef9acac1bf9a201997200c201a0801`), `inventory.json` (`9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`), `counters.json` (`8492c523b2cc4d51e74c3311a9d8aa06b941b06fe8cf807cd8bfcc7c7218930b`), and `decision.json` (`aeefae3a8c11fc890082c19010141333e64f4128f8e8154ca80402837de566e3`) SHA-256 digests match the packet; (2) live `origin/main` (`f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`) remains separately bound from tested commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` (tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`), which differs solely by `gradle/libs.versions.toml` (`agp` `9.4.1` → `9.5.1`, `record_sha256` `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`); (3) `toolchain-resolution.txt` confirms actual AGP `9.5.1` resolution; (4) collection is `Complete` with `0` collection errors, `219` suites / `1,347` tests passed (`0` failures/errors/skips), all applicable Tier 1/Tier 2 floors passed (`56.654%` repository instruction coverage), `:core:bluetooth` target counters (`304 / 365` instructions, `12 / 21` branches) are intact, and `decision.json` reports `baseline_refresh: Eligible` (`baseline_refresh_ready: true`). Accepted limitations: single API 35 x86_64 emulator profile (`emulator-5554`); hosted integration remains waived (`Unverified`); does not establish production signing/R8, other OEM/runtime destinations, candidate acceptance, or release readiness; AGP-only version-catalog transformation does not isolate coverage effects caused by the AGP upgrade; post-workload `run-as` cleanup warning for `com.chimali.fido2.test` is benign (test APK uninstalled by `connectedAndroidTest`); diagnostic/audit-only Android test source sets are excluded from production inventory while unknown source roots remain fail-closed. Publication requires authenticated owner/admin acceptance, guarded compare-and-swap, and archive read-back verification before candidate capture/comparison.

## Publication record

- Authenticated repository owner/admin acceptance: **Accepted** by `octaviordz` (repository owner, `admin`) at `2026-11-30T04:19:45Z`; immutable acceptance record ID `f46f281c-b451-43c7-adf2-c07a6f308da3`, SHA-256 `2a2d5eea73a551a12acd58a4b408b054c86043e8f4bb1fe93b781740598c9b45`, retained at `D:\temp\sec065-t162-candidate-evidence-publication\reviews\baseline-refresh\f3bdf59b-84be-4923-9820-7fbf27e4349e\f46f281c-b451-43c7-adf2-c07a6f308da3.json`. It binds the accepted reviewer decision SHA-256 `aeefae3a8c11fc890082c19010141333e64f4128f8e8154ca80402837de566e3` and a fresh trusted verifier rerun SHA-256 `1633b56716c5270f4a6e5e76a5d583528c4aee98b573709c8d7f12d7fdefbecd` against the exact run bundle.
- Guarded publisher attempt: **Failed before publication**. The exact trusted publisher rejected the current accepted index because it is already a transformed-target baseline (`TransformedTargetComparison`, run `04d6ab8d-d069-4144-bb62-3284fcf599ae`, tested tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`); current readiness logic only permits replacing an untransformed baseline whose tested tree equals the original `main` tree. No publication receipt was written and no archive update occurred. A live read-back confirmed the remote index still points to run `04d6ab8d-d069-4144-bb62-3284fcf599ae` with bundle digest `59431a0be31275f2ee679e2bdc9e4f2eafead1825ae36c5fdef14fe5b2863756`.
- Published run and bundle digest: **Pending** (`f3bdf59b-84be-4923-9820-7fbf27e4349e`, bundle SHA-256 `1358bc3e150f75fedf6c4d4bf991906392d7ab286d75e28ef1379aa428e4fe49`). The prior accepted run remains intact.
- Follow-up required: extend and validate the guarded publisher/readiness path for a transformed accepted predecessor, then recapture and re-review if the trusted measurement harness changes. An exploratory readiness change is committed locally as `9975c490` in the detached trusted-harness checkout; it changes `tools/coverage/coverage-common.ps1`, whose digest is bound by the reviewed run, and therefore is **not** part of the reviewed harness or eligible for publication. Its policy suite passed 568/568, but that does not replace a refreshed capture and review. Do not use it for publication or candidate comparison.
