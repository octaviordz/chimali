# T168 independent candidate security review packet

**Status:** Ready for a fresh, exact-candidate independent review. The reviewer disposition is pending; T168 remains open.

## Candidate and evidence identity

- Candidate commit: 9ff951cd194e9883a97ab763e7f89abd9a3bc3e9
- Candidate tree: f22c9ac3bc5a7dded22b2fc1c13273d9eaf77a1c
- Candidate capture: 04c995a9-849c-4266-b116-fb7df42ed1aa
- Candidate run bundle digest (trusted Get-CoverageBundleDigest): 759e4c96ee6a03c2a9673d228681da9cacc9b9b60822586dbe709fb341209e0d
- Candidate manifest digest: 1ad0f185896f7fdc5df8c227f9eb185ddde7d0011b294e9864622ce5ddc61d5f
- Canonical assessment decision digest: 3c6d449dd446c0ea6cfac3383e29e70b43e71b386609eb7ab7eb058e13857333
- Trusted coverage harness commit/tree: 72d7c2a363a380a006cbf4a086602cdb9892bfe6 / 324b3a72d6701e425d8b827b458e393de64abfd4 (clean at capture). The manifest binds 20 trusted tooling file hashes; see coverage-tooling-sha256.txt.
- Protected main at packet preparation: local origin/main and live origin both resolved to f1fd56baf8641cea99edc7fafa8725fdda21044c.

The complete candidate evidence is under candidate-run/. Its bundle digest was recomputed from both the original capture directory and this copy; the values matched. The assessment is under assessment/.

## Published comparison target

The candidate was canonically compared with the published T162 target baseline:

- Published target run: 5826020c-430c-4dc2-82cd-3bee8014a5ae
- Target archive branch/commit: swe/coverage-evidence at f882791344e10b2d378ce2cc0abcb615b4ad94d2
- Published bundle digest: 23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f (recomputed from the archived run and matched the published index)
- Original protected target: f1fd56baf8641cea99edc7fafa8725fdda21044c / tree 3a41f6da4b81d7d16e3d90afad6f1b0c9d881487
- AGP 9.5.1 tested transformed target: 7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6 / tree 8830363360905650fdf8206b1e5f30a6b8a4d62c
- Transform record digest: f8d01a1eae1c28438be596a36d1cfbcd824a10817af286ad5566e8eba01caa6e

The target index, manifest, inventory, counters, target review/acceptance and publication receipts are copied under published-target/. The original full target bundle remains available on swe/coverage-evidence; its digest is recorded above. baseline-resolution-captured.json preserves the resolver's capture-time output; baseline-resolution.json and comparison-provenance.json provide portable identities.

## Candidate capture and comparison result

The capture ran on an API 35 x86_64 Android ATD emulator (emulator-5554). It collected 303 suites: 292 required suites; 1,936 tests total, 1,932 executed and passed, 4 skipped, with 0 failures or errors. The four skips are recorded in the raw run. Collection completed. Capture emitted a run-as unknown-package warning while removing a temporary FIDO filter; the filter cleanup was not independently confirmed, and the collection/test decisions remained Complete/Passed.

The canonical comparison assessment reports:

- Collection: **Complete**
- Tests: **Passed**
- Coverage floors: **Passed**
- Target compatibility: **Compatible**
- Regression: **Passed**
- Comparison result: **Passed**
- Promotion eligibility: **false**
- Integration: **Unverified**
- Overall acceptance: **not granted** (overall_passed=false)

Candidate repository instruction aggregate is **68.288%** (106,866 covered / 49,628 missed instructions; policy floor 50%). The Tier 1 results are:

| Module | Instructions | Branches | Result |
|---|---:|---:|---|
| :core:security | 83.221% | 66.912% | Pass |
| :core:domain | 79.470% | 73.981% | Pass |
| :core:data | 89.823% | 80.952% | Pass |
| :feature:fido2 | 77.652% | 66.093% | Pass |
| :feature:authenticator | Not applicable; verified zero executable production instructions | Not applicable | Pass |

The run manifest records capture-stage floors/regression as Unverified; the later, separate canonical assessment applies the trusted verifier to the published baseline and records those gates as Passed. Review both artifacts and do not conflate capture-stage and assessment-stage decisions.

## Removed module treatment

Candidate evidence contains ChimaliRemovedModuleProofV2 for :core:bluetooth, bound to the exact original and transformed target identities, candidate commit/tree, published target inventory digest, target counter digest and target inventory entry digest. It records that the candidate project and source are absent, while preserving the target's 7 retained classes and original counters: instructions 304 covered / 61 missed; branches 12 covered / 9 missed. The candidate repository aggregate is calculated from the remaining candidate code. This evidence does not imply that missing or unmapped modules are acceptable; the proof-aware tooling tests must still fail closed for unproved omissions.

The proof is in candidate-run/removed-module-proof.json; copied target inventory and counters are in published-target/. The trusted comparison accepted the proof and the regression gate passed. The direct proof validator also passed against the copied target inventory and counters; its exact identities and preserved counts are recorded in removed-module-proof-verification.json. The trusted harness policy suite passed 580/580 cases, including altered-transform rejection, ordinary-promotion rejection, a valid removed module, unproven omission, unrelated omitted module, altered removal profile, and unauthorized removal. See coverage-policy-validation.md and the full coverage-policy-tests.log.

## Review scope and limits

This packet requests a fresh independent security review of candidate 9ff951cd only. The completed 347-row review for candidate 15473c6 is a separate historical review and is not transferred. The 347 rows in t168-independent-review-response-template.csv have blank reviewer fields and require fresh, candidate-bound dispositions.

Review the exact candidate source and evidence for every row, including whether the assertion is adequate, whether runtime and heap evidence applies, the disposition and rationale. Do not treat ordinary test execution or coverage as proof of secret erasure. Candidate-bound API 29 physical / API 35 ATD synthetic heap evidence is now provided in `heap-api29-api35-20261203/`. It covers five controlled lifecycle cohorts and records strong-root reachability plus unrooted terminal matches. This evidence is supplementary, does not cover every crosswalk row, and does not establish secure erasure or native/provider/OS cleanup. Earlier 15473c6 runtime and heap artifacts remain unbound to this candidate. Review applicability and limitations row by row; rows without adequate evidence should remain unresolved or be accepted only with a clearly bounded limitation.

Explicitly reassess the previously raised concern areas against this candidate:

1. Clipboard assertions and behavior after process termination.
2. Exceptional and cancellation cleanup paths.
3. Bluetooth exception handling and the removed legacy module's production relevance.
4. Test report attribution and exact source-to-report mapping.
5. Inventory descriptions and source-path changes.
6. FIDO hmac-secret derivation/signing behavior and vault deletion behavior.
7. The :core:bluetooth removal proof and its effect on target counts, candidate aggregate and regression evaluation.

The source inventory was rebound to the exact candidate. source-inventory-delta-from-prior-candidate.csv compares the refreshed 9ff951cd and reviewed 15473c6 source inventories (3 added, 3 removed, 29 modified, 699 unchanged paths). This is the security-inventory path/hash delta, not a complete repository diff. The crosswalk separately identifies two source paths no longer present in the candidate: HmacSecretProcessor.kt and the former feature-local CredentialListScrollBenchmark.kt. The implementation replaces HmacSecretProcessor with CredentialBoundHmacDeriver and corresponding zeroing coverage, renames the PRF value-object test, and moves the credential-list macrobenchmark source. Review those resulting paths and updated rationales directly. Two proposed inventory rationales (LocalProfileLifecycleTest.kt and PrfKeyDerivationZeroingTest.kt) did not match the prior proposal hashes and need direct source inspection; the current inventory still binds their exact candidate hashes.

Do not infer a production signing/R8, cross-OEM, physical-device, native/provider erasure, hosted integration, or release-readiness conclusion from this coverage comparison. Existing evidence limitations remain in force.

## Reviewer instructions

1. Check out candidate commit 9ff951cd194e9883a97ab763e7f89abd9a3bc3e9 and confirm tree f22c9ac3bc5a7dded22b2fc1c13273d9eaf77a1c.
2. Verify SHA256SUMS.txt, then run python verify-packet.py from this packet's repository checkout and python verify-candidate-source-inventory.py. Confirm the decision/run and target provenance digests above.
3. Independently inspect candidate source, the 347-row template and supporting evidence, including `heap-api29-api35-20261203/` and its `heap-evidence-row-map.csv` navigation aid. Treat the map as an author pointer only, decide row by row whether any evidence applies; record all five reviewer columns for every row, and state Unresolved where evidence is absent, out of scope, or too weak.
4. Add a dated reviewer record with reviewer name/role, exact candidate identity, overall disposition, rationale, accepted limitations, and explicit statuses for the prior concern areas. Keep integration/release acceptance separate.
5. Return the completed response file and review record with SHA-256 digests. Do not modify the original template or imply that the older candidate review carries forward.

## Packet contents

- candidate-run/ — complete candidate capture bundle (3,666 files).
- assessment/ — canonical comparison decision JSON and Markdown.
- published-target/ — published target index, run manifest/inventory/counters and review/publication receipts.
- t168-independent-review-response-template.csv — 347 candidate-bound rows; reviewer columns intentionally blank.
- t168-candidate-source-inventory-refresh-9ff951cd.json and verifier — candidate-bound source inventory and validation.
- source-inventory-delta-from-prior-candidate.csv — prior-to-current candidate security-inventory path/hash changes.
- comparison-provenance.json, baseline-resolution*.json, coverage-tooling-sha256.txt — portable comparison provenance and trusted tooling identity.
- coverage-policy-validation.md and coverage-policy-tests.log — 580 passing policy fixtures; removed-module-proof-verification.json — direct target-bound proof validation.
- heap-api29-api35-20261203/ — candidate-bound synthetic heap supplement, row navigation aid, digest manifest and sanitized per-dump reports; raw HPROFs remain outside Git under restricted access.
- SHA256SUMS.txt — packet file digests, excluding itself.



