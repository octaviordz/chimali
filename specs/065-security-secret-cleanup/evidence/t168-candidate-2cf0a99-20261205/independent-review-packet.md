# Independent security review packet — candidate 2cf0a99

## Review request

Independently review the exact candidate and the 348-row response template in this packet. Reassess the candidate-specific security findings and all earlier review concerns against this tree. Record a disposition and rationale for every row, including whether the supporting runtime or heap evidence applies to this exact candidate. Rows without adequate evidence should remain Unresolved.

Use `independent-review-instructions.md` for the verification commands, reviewer-owned CSV fields, prior concerns to reassess, and required return artifacts.

The completed e3ea020 review is preserved in its original packet. None of its row dispositions are carried forward here. The new template has blank reviewer fields and is bound to candidate 2cf0a99. T168 remains open and this packet is not an integration or release approval.

## Exact candidate and capture

- Candidate commit: 2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce
- Candidate tree: e31e5db2b5642527429d2e9aa5380389d98a961f
- Capture run: d7160b74-d02b-4149-8a40-a119394ddae7
- Trusted harness commit/tree: 72d7c2a363a380a006cbf4a086602cdb9892bfe6 / 324b3a72d6701e425d8b827b458e393de64abfd4
- Target main commit and original tree: f1fd56baf8641cea99edc7fafa8725fdda21044c / 3a41f6da4b81d7d16e3d90afad6f1b0c9d881487
- Published transformed comparison target commit/tree: 7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6 / 8830363360905650fdf8206b1e5f30a6b8a4d62c
- Published target run: 5826020c-430c-4dc2-82cd-3bee8014a5ae
- Target publication archive commit: f882791344e10b2d378ce2cc0abcb615b4ad94d2
- Target bundle digest: 23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f
- Android Gradle Plugin for the comparison target: 9.5.1, recorded as an explicitly transformed target. The original target identities remain separate.

The captured workload contains 304 suites and 1,937 tests: 1,933 passed, 4 optional skips, no failures or errors. The four skips are in the optional LeakCanaryMnemonicOwnerTest suite. Candidate repository instruction coverage is 68.294%, above the 50% repository floor. All applicable module floors passed.

The canonical comparison decision is Passed: collection Complete, tests Passed, floors Passed, comparison Compatible, and regression Passed. It is ComparisonOnlyTransformedTarget; promotion_eligible is false, integration is Unverified, and publication is Pending. This result does not establish release readiness.

The initial verifier attempt against the retained local target copy failed closed because that copy lacked 206 manifest artifacts. Its failed decision and explanation are retained under superseded-local-baseline-verification. The final passing decision uses the complete bundle from the recorded publication archive commit.

## Removed module treatment

The candidate run contains a removed-module proof bound to this exact candidate commit/tree, the original and transformed target identities, and the published target inventory/counters. It records :core:bluetooth as RemovedFromCandidate, preserves the target module counters, and calculates the candidate aggregate from remaining modules. The proof and its target inputs are included in this packet.

## Candidate changes since e3ea020

The candidate adds ClipboardErrorTest in common tests. Its exact-candidate XML report is included in the candidate run; the standalone focused host-test receipt is retained under clipboard-error-hosttest-source-evidence. The test checks fixed error messages and discards throwable causes using synthetic markers.

The candidate also updates the vault README to the accepted 30-second best-effort clipboard policy, and includes the clipboard observer controller fix and synthetic replacement checks. These changes are visible in candidate-source-delta.md.

The exact-candidate behavioral follow-up at `behavioral-followup-evidence.md` maps retained host tests for unsupported CTAP `hmac-secret` handling and signed assertions, plus the synthetic vault deletion instrumentation case, to their candidate source blobs, source SHA-256 digests, report paths and report hashes. It states the evidence limits and asks the reviewer to assess the relevant rows; no reviewer disposition is prefilled.

## Evidence limits and prior concerns

- The capture emitted a post-workload run-as cleanup warning for an unknown temporary test package. The run is recorded Complete and the verifier passed; the warning is retained as a cleanup limitation.
- Fresh candidate-bound heap captures are included under `heap-api29-api35-20261205/`: ten synthetic runs and 40 HPROFs across API 29 Mi A2 and API 35 ATD. The supplement supports only enumerated strong-root reachability; unrooted terminal matches remain and erasure is not established. Six fresh clipboard lifecycle observations are included under `clipboard-api29-api35-20261205/`: scheduled cleanup passed on both devices; the marker remained past deadline after ordinary process termination on both; force-stop app cleanup is Unverified. E3 heap and clipboard evidence was not reused.
- No production signing/R8, hosted integration, live CTAP2/HID ceremony, OEM/runtime destination, or native/provider/storage/physical-erasure claim is made.
- The e3 reviewer identified the moved macrobenchmark and replacement credential-bound HMAC helper. The updated source inventory and blank review template expose the current paths. The prior e3 correction request remains separate; do not infer an e3 disposition for this candidate.
- `inventory-refresh-summary.json` retains five historical proposal-hash mismatches with both proposed and exact-candidate hashes. The corresponding candidate source rationales were manually rechecked and recorded in the inventory generator; these mismatches are disclosed and are not represented as hash matches. Two usage rows (`U-FIDO-LOCAL-PROFILE-DB-TEST-001` and `U-FIDO-PRF-DERIVATION-TEST-OWNER-001`) were also corrected against the exact-candidate source and reports. Independent review of those changes is still required.
- `test-report-attribution-audit.json` is bound to this candidate capture. A scan of all 269 candidate-run JUnit XML files found 304 suites and 1,937 test cases, zero failures/errors, four skips, no malformed XML, and no duplicate `(classname, name)` pairs within a report. The LocalProfile device-test report contains seven passing cases on API 35 ATD; the PRF zeroing host report contains one passing case. This audits names and attribution in the retained reports, not assertion adequacy or hosted CI provenance.

## Packet contents

- candidate-run/d7160b74-d02b-4149-8a40-a119394ddae7/: complete candidate coverage capture, inventory, counters, JUnit reports, removed-module proof, and sealed changed-paths file.
- canonical-comparison/: trusted verifier decision for the candidate against the published target baseline.
- published-target-readback/: complete 3,350-file bundle extracted from the exact publication archive commit, its accepted baseline index, and publication receipt. All 3,349 manifest artifact entries are present.
- superseded-local-baseline-verification/: initial failed decision retained with the reason it was superseded by complete archive read-back.
- t168-candidate-source-inventory-2cf0a99.json: exact candidate inventory covering 731 files and 637 usages.
- inventory-refresh-summary.json: exact-candidate refresh counts, five retained proposal-hash mismatches, and the rationale/usage rows manually reassessed.
- test-report-attribution-audit.json: exact-candidate scan summary for all retained JUnit XML reports.
- independent-review-instructions.md: transferable reviewer workflow and required return artifacts.
- t168-independent-review-response-template.csv: 348 blank reviewer rows, refreshed against the exact candidate.
- clipboard-error-hosttest-source-evidence/: focused host-test receipt and hash list; the candidate-bound report is also in candidate-run.
- heap-api29-api35-20261205/: exact-candidate synthetic heap supplement, sanitized 40-checkpoint analysis, manifest, and row navigation aid.
- clipboard-api29-api35-20261205/: six exact-candidate synthetic lifecycle receipts for scheduled cleanup, ordinary process termination, and force-stop on API 29 and API 35.
- SHA256SUMS.txt: hashes for all packet files except the checksum file itself.

## Reviewer record

Reviewer name / role:

Review date:

Disposition:

Rationale and accepted limitations:

Candidate-specific row-level response: complete t168-independent-review-response-template.csv without changing packet-owned identity or evidence fields.
