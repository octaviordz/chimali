# T162 AGP 9.5.1 target refresh review

## Review request

Please independently review this exact target-baseline refresh before publication. Record your disposition, findings, and accepted limitations in **Reviewer record** below. Prior captures remain preserved. This recapture uses the validated transformed-predecessor readiness path and supersedes earlier review packets for this target refresh.

## Candidate for review

- Repository: `octaviordz/Chimali`
- Target run: `332f0f71-39ae-4628-afa7-62225723b957`
- Immutable run bundle: `D:\temp\sec065-t162-target-run-refresh-5\332f0f71-39ae-4628-afa7-62225723b957`
- Bundle SHA-256: `1e4b930242ee776db45a6a200ecbf9dfd1674736a8f4db2acf9ac8dfe35e0de3`
- Manifest SHA-256: `adeca6b9f3b8745dd4db4ab7071cf47c50221a0ed0cf3d890810b4d96311c6d7`
- Inventory SHA-256: `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`
- Counters SHA-256: `928fcd5b6b1c66e6264bc4629ba351548ad0c0abe4272a19f2b4a86e15e9e3e7`
- Trusted verifier decision: `D:\temp\sec065-t162-target-assessment-refresh-5\decision.json`
- Decision SHA-256: `58da6f7d35dcee6507f008626a0f6874922307c4897c0979d49ce1e97d237189`
- Decision report: `D:\temp\sec065-t162-target-assessment-refresh-5\decision.md`
- Trusted harness commit/tree: `899a17edb0d1abc61070855692e57b26d9525cba` / `f61a652cd58129b9b8f1f1a148520fd52bfd3555` (clean checkout)
- Measurement fingerprint: `81e1220d8d54106c9292cfa10364b23ba6cb4771ab2dc0148e0797797ca42097`

## Identity and transformation

- Protected `main` original target: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Tested target: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`.
- Transformation: one version-catalog entry in `gradle/libs.versions.toml`, AGP `9.4.1` → `9.5.1`; record SHA-256 `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`.
- `toolchain-resolution.txt` confirms actual AGP `9.5.1` resolution. This is a comparison-only transformed target, not an unmodified build of `main`; it does not isolate coverage effects caused by the AGP upgrade.

## Results

- Collection: **Complete**.
- Test suites: **219**; executed/passed: **1,347 / 1,347**; failures: **0**; errors: **0**; skipped: **0**.
- Policy floors: **Passed**. Repository instructions: `75,384 / 133,061` (**56.654%**, floor 50%); repository branches: `4,691 / 8,024`. All applicable module floors passed.
- Compared with prior run `f3bdf59b` on the same tested tree, all instruction counts and denominators are unchanged. One FIDO2 branch is no longer hit (`3,367 / 5,510` → `3,366 / 5,510`), moving the repository branch numerator from `4,692` to `4,691` with denominator `8,024`; no floor changed. The run-to-run difference is unexplained and is included for reviewer assessment.
- `:core:bluetooth` remains in the protected target and target inventory: 7 retained classes; instructions `304 / 365`; branches `12 / 21`. These original target measurements will remain intact if the candidate removes the module.
- Trusted verifier decision: target refresh **Eligible**, `baseline_refresh_ready: true`. General overall result is not a pass because publication remains pending and hosted integration remains Unverified.

## Changed trusted method

The refreshed trusted harness includes a V2 removed-module proof contract. It binds the original target commit/tree, tested transformed-target commit/tree, candidate commit/tree, and exact target inventory/counter digests. It requires an explicit `:core:bluetooth` removal disposition and candidate project/source absence; missing, legacy, altered, or incomplete proof remains fail-closed. Policy tests passed **569/569**, including legitimate removal, accidental omission, tampered original-target/candidate identities, altered inventory/counters, preserved target counts, candidate aggregate from remaining modules, floor/regression decisions, and rejection of transformed evidence from ordinary promotion. The exact clean harness used for this run is commit `899a17edb0d1abc61070855692e57b26d9525cba` (tree `f61a652cd58129b9b8f1f1a148520fd52bfd3555`). It includes validated readiness for an accepted transformed predecessor, with a full publisher fixture for that path.

## Current accepted baseline and publication gate

The archive index still points to transformed run `04d6ab8d-d069-4144-bb62-3284fcf599ae`, bundle digest `59431a0be31275f2ee679e2bdc9e4f2eafead1825ae36c5fdef14fe5b2863756`. Its original target and tested tree match this run, while its policy/harness fingerprint and counters digest differ. The transformed-predecessor refresh path is covered by the 569-test policy suite and a passing guarded-publisher lifecycle fixture. This exact refreshed run still needs independent review, authenticated owner/admin acceptance, guarded compare-and-swap publication, and archive read-back before candidate capture/comparison.

## Limitations for reviewer consideration

- One API 35 x86_64 Android emulator profile (`emulator-5554`) was used.
- Hosted integration remains waived and Unverified.
- This does not establish production signing/R8, other OEM/runtime destinations, candidate acceptance, or release readiness.
- The target used a documented AGP-only version-catalog transformation; observed coverage cannot be attributed solely to the candidate.
- A post-workload Android `run-as` cleanup warning was recorded because `com.chimali.fido2.test` was no longer installed; the Gradle workload completed, tests passed, and evidence is retained.
- The policy explicitly excludes diagnostic/audit-only Android test source sets from production inventory. Unknown source roots remain fail-closed.

## Reviewer record

- Reviewer / role: **Pending independent review**
- Disposition: **Pending**
- Review date: Pending
- Findings and accepted limitations: Pending; record a decision against this exact run, manifest, bundle digest, transformed tree, and trusted harness. Do not carry forward the disposition of the prior capture.

## Publication record

- Independent review of this exact refreshed run: **Pending**
- Authenticated repository owner/admin acceptance: **Pending**
- Guarded publisher receipt and archive read-back: **Pending**
- Published run and bundle digest: **Pending**
- Prior accepted run remains preserved until guarded refresh succeeds.
