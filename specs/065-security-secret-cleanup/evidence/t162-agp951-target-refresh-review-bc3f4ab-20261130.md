# T162 AGP 9.5.1 target refresh review

## Review request

Please independently review this exact target-baseline refresh before publication. Verify the run bundle and hashes, the protected `main` identity, the one-file AGP transformation, the trusted harness, collection and floor results, and the stated limitations. Record a disposition below. This review applies only to this target run; it is not candidate acceptance, integration acceptance, or release approval.

## Exact run under review

- Repository: `octaviordz/Chimali`
- Run ID: `584b3eff-c473-4b5b-b138-03c31fe8ccfe`
- Immutable run bundle: `D:\temp\sec065-t162-target-run-refresh-bc3f4ab\584b3eff-c473-4b5b-b138-03c31fe8ccfe`
- Bundle SHA-256: `48ad0f4276eb14ee1774c6a0e823995438b53e58bb0fd7ae7b5e33c1ca64a6ff`
- `manifest.json` SHA-256: `0061a732ce42a77a8d1d03699c38c1d0e44fa22bcd6bbb19ea06f14a3106900f`
- `inventory.json` SHA-256: `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`
- `counters.json` SHA-256: `eff6f4dc8d10f572f023e38b0bc02ab12147c67541311c7327f6c87f1310239b`
- Trusted verifier decision: `D:\temp\sec065-t162-target-assessment-bc3f4ab\decision.json`
- Decision SHA-256: `754d2e40392bcadffd44c716aaf8f29ef7fd4fc1767d54c305fbc50a01741b05`
- Decision report: `D:\temp\sec065-t162-target-assessment-bc3f4ab\decision.md`
- Trusted harness checkout: `D:\temp\chimali-t162-harness`
- Harness commit/tree: `bc3f4abb8bb61dad2aada4494e4918c8da26dd8a` / `279269cf8519f155d2351dca85df8fc5fcbf5a3a`; clean checkout.
- Current accepted baseline before this refresh: run `cd35cf15-824c-4cad-89cc-3da0e02ebf4d`, bundle SHA-256 `51c75a81e1f1480916450bd7c2bd79e340f5f6ab69bd54e3180fcbc121e158c5`.
- Portable reviewer handoff: `D:\temp\sec065-t162-review-delivery-bc3f4ab-portable.zip`; its `SHA256SUMS.txt` binds the copied run bundle, verifier decision, trusted harness and policy-test sources, validation logs, transformation inputs, formal packet, and reviewer instructions.

## Target identity and transformation

- Protected `origin/main`, independently checked during capture and review preparation: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Tested transformed target: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`.
- Transformation: one `gradle/libs.versions.toml` entry changes AGP `9.4.1` to `9.5.1`; transform-record SHA-256 `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`.
- Actual AGP resolution is retained in `toolchain-resolution.txt`; the manifest reports AGP `9.5.1`.
- This is an explicitly transformed, comparison-only target measurement. It is not represented as an unmodified build of `main`, and it does not isolate coverage effects caused by the AGP upgrade.

## Results and independent preparation checks

- Collection: **Complete**; required tests: **Passed**.
- Test workload: **219 suites, 1,347 tests**, zero failures, errors, or skipped tests.
- Policy floors: **Passed**. Repository instructions: `75,384 / 133,061` (**56.654%**, 50% floor). Repository branches: `4,692 / 8,024`.
- `:core:bluetooth` remains in the measured target inventory: instructions `304 / 365`; branches `12 / 21`; 7 retained classes. Its counts are preserved for candidate comparison if the candidate deletes the module.
- The repository and per-module branch counts match the previously accepted target run `cd35cf15`; no run-to-run counter delta was found.
- The verifier reports `baseline_refresh: Eligible` and `baseline_refresh_ready: true`. Overall pass remains false because publication is pending; integration remains Unverified.
- Independent packet preparation recomputed all **3,349** manifest-listed artifact hashes: 3,349 present, 0 missing, 0 mismatched, and 0 unlisted payload files (excluding the manifest itself).
- The target and harness checkouts were clean. The live `origin/main` still resolved to the original target commit above.
- Harness validation: policy suite **580/580 passed**; policy validation passed; commit hook local CI passed Ktlint, Detekt, release lint, compilation, and local Android host tests.

## Limitations

- One API 35 x86_64 Android emulator profile (`emulator-5554`) was used.
- Hosted integration remains waived and Unverified.
- This target review does not establish candidate acceptance, production signing/R8 behavior, other OEM/runtime destinations, or release readiness.
- The AGP-only transformation means observed coverage cannot be attributed solely to the candidate.
- A post-workload Android `run-as` cleanup warning was recorded because `com.chimali.fido2.test` was no longer installed; the Gradle workload completed and the evidence is retained.
- Diagnostic/audit-only Android test source sets are excluded from production inventory; unknown source roots remain fail-closed.

## Reviewer record

- Reviewer / role: **Codex, independent security and evidence reviewer**
- Disposition: **Approved with limitations**, for this exact target refresh only.
- Review date: **2026-11-30**.
- Findings and accepted limitations: Recomputed the bundle digest and the manifest, inventory, counters and decision digests listed above; all matched. All 3,349 manifest-listed artifact hashes matched, with no unlisted payload files. The portable ZIP matched SHA-256 `7d7071fd5923f925d9eb3b49e4665002719e469c25216c28250cea52dee16028`; its internal copies were not independently audited. GitHub's live `main` commit and tree matched the packet; local Git resolved both original and transformed trees and the complete diff consists only of the stated one-line AGP change. The manifest binds the stated transform record; the retained resolution report records `com.android.tools.build:gradle:9.5.1` (report SHA-256 `7806aadd96d10a5edeac30d56cbeab930c91bf0017df2743d4205c4135e2ecdd`). The trusted harness checkout was clean at the stated commit and tree. Its change includes explicit comparison-only and promotion guards; this target review is not a full security audit of all candidate comparison paths.
- Independently reran the trusted verifier for this bundle with `-TargetBaselineRefresh` into `D:\temp\t162-independent-review-584b3eff`: exit zero, collection Complete, tests Passed, floors Passed, and baseline refresh eligible. Independent decision SHA-256 `b1ea7ac93f5c2c66411c7f550b34d2a82252c8ac8016321d29f4dc68c187692a`. The manifest totals 219 suites and 1,347 tests with zero failures, errors or skips. Root counter values in all 15 repository and module XML reports match the prior `cd35cf15` run. The earlier one-branch variation relative to run 332 remains unexplained; it does not authorize a regression tolerance or waiver. The 580-case suite and local CI are reported preparation evidence; this review did not rerun them or the device workload.
- Accepted limitations: one API 35 emulator profile; hosted integration waived and Unverified; no claim about production signing/R8, other OEM/runtime destinations, candidate acceptance or release readiness; transformed target does not isolate AGP upgrade effects; diagnostic/audit-only source exclusions as stated. The post-workload `run-as` warning remains a cleanup observation, not proof of complete device cleanup. Prior approval does not transfer to this run.
- Publication eligibility: **Eligible for the target-refresh publication workflow**, conditional on separate authenticated owner/admin acceptance, guarded compare-and-swap with fresh live-target and index checks, and verified archive read-back. This review does not itself publish or authorize integration promotion. Candidate capture and canonical comparison remain outstanding; T162 remains open.

## Publication record

Independent review and authenticated owner/admin acceptance are recorded above. Guarded publication succeeded to `swe/coverage-evidence` at archive commit `adb3566c195c984af467bad17d1cf8a13dd422ec`; receipt `D:\temp\sec065-t162-target-assessment-bc3f4ab\publication-receipt.json` has SHA-256 `6e61af08775bca1978b9f0a4fa210b39a35e531b4541e9f877258b9bd9b2168e` and reports content read-back verified. The archive's current index was independently fetched and verified against target run `584b3eff-c473-4b5b-b138-03c31fe8ccfe`, its bundle digest, and transformed-target provenance.

Candidate capture `e1687a08-9385-4973-89c0-56f011f80473` and canonical transformed-target comparison are recorded in [the T162 comparison evidence](t162-canonical-comparison-584b3eff-e1687a08-20261130.md). The comparison passed floors, compatibility and regression checks using the proof-bound `:core:bluetooth` removal. It remains comparison-only: promotion is ineligible and integration is Unverified. This packet does not authorize ordinary integration promotion or release acceptance.

The above first capture used the workspace collector and was superseded after a tooling provenance check. The final trusted-harness capture and canonical comparison are recorded in `t162-canonical-comparison-584b3eff-e31b3f82-20261130.md`; only that final run is used to close the scoped comparison task.
