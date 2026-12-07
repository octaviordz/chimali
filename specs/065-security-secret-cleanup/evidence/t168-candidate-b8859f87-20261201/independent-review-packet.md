# T168 Candidate Security Review Packet — `b8859f87`

Date: 2026-12-01 (candidate capture completed 2026-12-02 UTC)

Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`  
Candidate tree: `21a4afea277fba8833bb51625c66d135eed7beea`  
Branch at capture: `lab/or/chimali`

## Review requested

Please perform an independent security review of this exact candidate. Complete all 347 rows in `t168-independent-review-response-template.csv`, including assertion adequacy, runtime applicability/evidence, heap applicability/evidence, disposition and rationale. Reviewer fields are intentionally blank. Verify each source mapping against the exact candidate tree. Preserve unresolved or unsupported claims where candidate-bound evidence is missing; do not infer acceptance from earlier candidates.

This is a **candidate security review**, separate from the AGP 9.5.1 target-refresh review. The target-refresh disposition applies only to target baseline run `5826020c-430c-4dc2-82cd-3bee8014a5ae`; it does not approve this candidate.

## Evidence to inspect

- `capture-and-comparison.md` — exact candidate, trusted harness, target, capture outcome, canonical comparison, removal treatment, limitations and decision digests.
- `candidate-source-inventory.json` — exact candidate inventory (732 files / 637 usages).
- `t168-independent-review-response-template.csv` and `crosswalk-summary.json` — 347 source-mapping rows; reviewer fields remain blank, and no source paths were removed.
- `candidate-test-report-catalog.csv` and `build-test-report-catalog.py` — hash-verified catalog of 268 test XML reports from the candidate run (1,934 tests, zero failures/errors, four heapAudit-gated skips).
- `candidate-report-crosswalk-summary.json` and `reconcile-candidate-report-links.py` — exact-candidate report pointers on 85 rows (102 suite links; 64 source files, with hashes on 84 rows) found by matching historical evidence-ID tokens to test-suite names. The other 262 rows have no such token match. These are navigation aids only; they do not establish assertion adequacy or mean that no test executed when unmatched.
- `candidate-test-suite-index.csv` — one row for each of the 302 unique suites in the candidate run, with exact test methods, counts, report paths and hashes, plus candidate test-source paths and hashes where source attribution is available. The packet verifier checks this index against the captured XML and candidate Git blobs. The index is for navigation and traceability only; it does not determine whether assertions adequately cover a security requirement.
- `removed-module-proof.json` — exact candidate/target binding and `:core:bluetooth` removal proof.
- `candidate-run/8698d9e8-fd18-429c-9966-1e5715a0eae2/` — complete collection bundle, reports, counters, manifest and removed-module proof.
- `assessment/decision.json` and `assessment/decision.md` — trusted canonical comparison decision.
- `accepted-baseline-resolution.json` — accepted transformed-target baseline resolution.
- `keystore-alias-focused-run/` — exact-candidate rerun of the focused tests on Mi A2/API 29 and API 35 ATD, with both raw XML reports and the Gradle transcript. `capture-and-comparison.md` records the candidate blob hashes verified from Git. The older `t168-keystore-alias-isolation-worktree-20261201/README.md` is only historical worktree evidence: its recorded source hashes do not match this candidate and its results are not attributed to this candidate.
- `heap-evidence-applicability.md` — historical f7-to-b8859 source-equivalence context and the exact b8859 heap refresh. The new report records all five synthetic cohorts on physical API 29 and API 35, 40/40 positive controls, restricted artifact manifests and limits. Review the exact b8859 captures; prior dispositions still do not carry forward automatically.
- `heap-api29-api35-candidate-b8859f87-20261202.md` — candidate-bound build, APK/source hashes, device runs, reference-aware results and explicit heap-claim limits. Raw HPROFs remain outside Git in ACL-restricted directories; manifest digests and access paths are recorded.

The package is protected by `SHA256SUMS.txt`; verify it before review. `verify-candidate-source-inventory.py` and `verify-packet.py` are included for candidate/source and packet integrity checks. The current checkout must remain at the candidate commit for `verify-packet.py` to pass.

## Rows without a report-name match

The 262 unmatched rows span production and test sources; this is not a claim that those usages have no tests. The largest source-set groups are `androidMain` (106 rows), `main` (41), `commonMain` (35), `androidDeviceTest` (24), and `androidTest` (16). The most frequent overlapping classification labels are `CLS-FIDO-002` (79 rows), `CLS-FIDO-001` (63), `CLS-VAULT-001` (52), `CLS-KEY-001` (29), `CLS-FIDO-004` (29), and `CLS-ERR-001` (26). These are inventory grouping counts, not severity ratings. The reviewer should determine row by row whether candidate tests or runtime evidence apply, and record justified inapplicability or unresolved gaps.

## Required reassessment

The earlier candidate `15473c612ff89c472805f945170854afad6d0bc3` was not accepted overall. G.H.'s narrow acceptances and limitations for that candidate are context only; neither those dispositions nor the later `f7c404d` review carry forward automatically. Reassess these prior concerns against `b8859f87` and explicitly classify each as **Resolved**, **Still open**, or **Unsupported**, with source/test/evidence basis:

1. Clipboard test assertions and post-termination behavior.
2. Exceptional cleanup paths.
3. Bluetooth exception handling.
4. Test-report attribution and accuracy.
5. Inventory descriptions and rationale accuracy.
6. FIDO `hmac-secret` and signing behavior.
7. Vault deletion behavior.
8. Test-owned Android Keystore alias isolation introduced in this candidate.

The `f7c404d` heap captures are not exact-candidate artifacts. Review `heap-evidence-applicability.md` and explicitly decide whether the source-equivalence argument supports any limited carry-forward; otherwise keep dependent rows unresolved and specify the exact-candidate evidence needed. The coverage capture skipped four heap-owner tests because they require the separate `heapAudit` target. The successful coverage comparison and focused alias instrumentation do not establish physical/native/provider erasure, production signing/R8 behavior, persistent-storage deletion, clipboard behavior after process termination, broad OEM/runtime coverage, or live Bluetooth HID behavior.

## Reviewer record (complete during review)

- Reviewer name / role:
- Independence from implementation author:
- Review date:
- Candidate commit and tree verified:
- Packet checksum verification result:
- 347-row response file and SHA-256:
- Prior-concern dispositions and evidence references:
- Accepted limitations / unresolved rows:
- Overall disposition (Accept / Accept with limitations / Reject / Pending):
- Rationale:

## Current implementation status

Candidate collection and canonical transformed-target comparison passed. Comparison-only evidence is not eligible for promotion: `promotion_eligible` is `false`, integration remains `Unverified`, and T168 remains open pending the independent candidate security review and unresolved evidence gates.
