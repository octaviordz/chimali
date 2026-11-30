# T162 AGP 9.5.1 target refresh review — harness 20df2909

## Review request

Please independently review this exact target-baseline refresh. Record your disposition, findings, and accepted limitations in **Reviewer record** below. This packet supersedes the prior 332f0f71 review for any future baseline publication; the prior review, publication, archive receipt, and capture remain intact. This refresh is required because the trusted harness was corrected after candidate preflight found that proof-derived module exclusions were not forwarded into host workload inventory validation.

Review only the immutable run and decision identified below. Confirm the protected `main` identity and all digests independently. Do not treat the prior reviewer disposition as approval of this run. Publication still requires separate authenticated repository owner/admin acceptance, guarded publication, and archive read-back verification.

## Exact evidence under review

- Repository: `octaviordz/Chimali`
- Target run: `cd35cf15-824c-4cad-89cc-3da0e02ebf4d`
- Immutable run bundle: `D:\temp\sec065-t162-target-run-refresh-20df2909\cd35cf15-824c-4cad-89cc-3da0e02ebf4d`
- Bundle SHA-256: `51c75a81e1f1480916450bd7c2bd79e340f5f6ab69bd54e3180fcbc121e158c5`
- `manifest.json` SHA-256: `d3cdd2f86d961ab17dffb30eea1bdcad07d9514c0588458c80d0021c63a69f5f`
- `inventory.json` SHA-256: `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`
- `counters.json` SHA-256: `7d27339d0a863070156c343d43832c94e1cdc24579c01f508b0c9e5a55f1a602`
- `toolchain-resolution.txt` SHA-256: `7e1f023437247579d63ec0e0a83af83c113e778dc687b53b04ec90f9a1172340`
- Trusted verifier decision: `D:\temp\sec065-t162-target-assessment-20df2909\decision.json`
- Decision SHA-256: `01914188ce40f0927aac8d748430e454a5e1c0acd672027db5158319e4dc41e0`
- Decision report: `D:\temp\sec065-t162-target-assessment-20df2909\decision.md`
- Trusted harness checkout: `D:\temp\chimali-t162-harness`
- Trusted harness commit/tree: `20df2909a3bc355ed00e78a3f2ae963e7fc9f41d` / `f947f7bae7bda203ba61da1190960fd313f28d38` (clean)
- Measurement fingerprint: `a4509a05c8e9bbf5e3b66f1d936bd48abbfaedb814a4d5c49faf9b91b6feebcc`

## Target identity and transformation

- Protected live `origin/main`: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` (rechecked 2026-11-30 UTC; matches the original target in the accepted transformed baseline).
- Tested comparison target: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`.
- The tested tree differs from original `main` only in `gradle/libs.versions.toml`, changing AGP `9.4.1` to `9.5.1`. The transformation record SHA-256 is `f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e`.
- This is an explicitly transformed comparison target. It is not an unmodified build of `main` and does not isolate coverage changes caused by the AGP upgrade.
- Resolved AGP is `9.5.1`; the toolchain resolution artifact records actual plugin resolution.

## Harness correction and validation

The repaired trusted harness commit `20df2909…` forwards only validated, proof-derived excluded module paths into `Test-WorkloadTaskInventory`. This fixes the candidate capture preflight rejection for the legitimately removed `:core:bluetooth` module. It does not weaken checks for unproven removal or any other missing module.

Validation on this exact harness revision:

- Full policy fixture suite: **572 passed, 0 failed** (`D:\temp\sec065-t162-harness-policy-full-20261130.log`).
- New focused fixtures: proof-backed Bluetooth host-task omission accepted; omission without proof rejected; omission of `:core:common` rejected even when Bluetooth removal proof is supplied.
- Local CI and the repository pre-commit checks completed successfully during the harness commit.
- Existing removed-module proof validation continues to bind target original/tested identities, candidate identity, target inventory/counter digests, and project/source absence; target `:core:bluetooth` counts remain in the target baseline.
- Ordinary integration promotion continues to reject transformed-target evidence.

## Capture and verification results

- Capture status: **Complete**; test status: **Passed**.
- Suites: **219**; tests executed/passed: **1,347 / 1,347**; failures/errors/skips: **0 / 0 / 0**.
- Trusted verifier: `baseline_refresh: Eligible`, `baseline_refresh_ready: true`; collection **Complete**; floors **Passed**. Overall pass remains false because publication is pending and integration is Unverified.
- Repository instructions: **75,384 / 133,061 (56.654%)** against the 50% floor.
- Repository branches: **4,692 / 8,024**.
- `:core:bluetooth` target counters remain intact: **304 / 365 instructions**, **12 / 21 branches**.
- One post-workload cleanup warning says `run-as: unknown package: com.chimali.fido2.test`; the Gradle workload completed, capture reports tests passed, and the warning is retained in run output.

### Run-to-run branch variation requiring reviewer assessment

Compared with previously published target run `332f0f71-39ae-4628-afa7-62225723b957` (harness `899a17ed…`), the new run has one additional covered branch in `:feature:fido2`, with no instruction or denominator change. The report isolates it to `com/chimali/fido2/presentation/management/CredentialManagementViewModel$deleteCredential$1`: old run `(6 covered, 2 missed)`, new run `(7 covered, 1 missed)`. The new run matches the earlier same-tested-tree `f3bdf59b` branch count. The reason for the run-to-run variation is unknown; repository and module floors are unchanged. Please state whether this residual nondeterminism is acceptable for publication and what limitation should be retained.

## Current publication state and next gates

The previous accepted baseline `332f0f71` remains published and read-back verified at archive commit `ddb8298264590e0cd16403e9303fa79dbd7a2e43`. This new run has not been published. Its reviewer disposition must be recorded first; then authenticated owner/admin acceptance, guarded compare-and-swap publication, and independent archive read-back are required. Candidate capture and canonical comparison must then be rerun against the newly published baseline using the same trusted harness. Earlier candidate evidence remains preserved but cannot satisfy those gates because it used the old harness or old baseline.

## Limitations for reviewer consideration

- One API 35 x86_64 Android emulator profile (`emulator-5554`) was used.
- Hosted integration remains waived and Unverified.
- This does not establish production signing/R8, other OEM/runtime destinations, candidate acceptance, or release readiness.
- The target used a documented AGP-only version-catalog transformation; observed coverage cannot be attributed solely to the candidate.
- The FIDO2 branch counter varied by one between same-tree runs as documented above; the cause is unknown.
- The post-workload Android `run-as` cleanup warning is retained; tests and collection completed.
- Diagnostic/audit-only Android test source sets are excluded from production inventory; unknown source roots remain fail-closed.

## Reviewer record

- Reviewer / role: **Codex, independent security and evidence reviewer**
- Disposition: **Approved with limitations**, for this exact target refresh only.
- Review date: **2026-11-30**.
- Identity and integrity: independently recomputed the stated bundle and component SHA-256 values and the retained decision digest; all matched. All 3,349 manifest-listed artifacts matched their digests. The manifest identifies run `cd35cf15-824c-4cad-89cc-3da0e02ebf4d`, the stated fingerprint and transform record. GitHub's live `main` API returned the stated original commit and tree; local Git independently resolves both stated commit/tree pairs, and the full tree diff contains only the one-line AGP 9.4.1 to 9.5.1 catalog change. The recorded transformation digest is bound by the manifest and verified by the trusted verifier. The retained Gradle resolution report identifies the Android plugins and `com.android.tools.build:gradle` at 9.5.1. The harness checkout was clean and resolved to the stated commit and tree.
- Validation: independently reran `verify.ps1` from that harness with this bundle, its policy and `-TargetBaselineRefresh`, writing only to `D:\temp\t162-independent-review-cd35-20261130`; it exited zero and reported collection Complete, tests Passed, floors Passed, and `baseline_refresh_ready=true`. The independently produced decision SHA-256 is `290990f4a6b348cd88bee52a80bbfc9281020eb2874faa30b9f7fd719256f839`. Manifest suite totals are 1,347 tests and zero failures, errors or skips. The retained full policy log reports 572 passed and zero failed; this review did not rerun that suite or the device workload.
- Findings and accepted limitations: independently inspected the two FIDO2 XML reports and confirmed the named class changed from 6 covered / 2 missed branches to 7 covered / 1 missed. Its cause remains unknown. This single-branch variation is acceptable for publishing this measured baseline with that uncertainty explicitly retained; it is not evidence of deterministic coverage and does not authorize a tolerance, adjustment, or waiver of the exact candidate regression rule. A later regression at this boundary must be reported and investigated rather than dismissed as noise. The post-workload `run-as` unknown-package warning remains an unresolved cleanup observation; the retained test and collection evidence does not show it invalidated the workload, but this review does not establish device cleanup beyond that evidence. Accept the stated single API 35 emulator, hosted waiver, production signing/R8, OEM/runtime, diagnostic-source exclusion, and AGP transformation limitations. This is not candidate or release acceptance and does not isolate AGP upgrade effects. The previous run's approval was not relied upon as approval of this run.
- Publication eligibility and conditions: **Eligible for the target-refresh publication workflow**, subject to separate authenticated owner/admin acceptance, guarded compare-and-swap publication with fresh live-target and index checks, and verified archive read-back. This review does not itself accept or publish the baseline. Candidate capture and canonical comparison remain required; T162 remains open.

## Publication record

- Independent reviewer disposition for this exact run: **Pending**
- Authenticated repository owner/admin acceptance: **Pending**
- Guarded publisher receipt and archive read-back: **Pending**
- Published run and accepted-index digest: **Pending**
