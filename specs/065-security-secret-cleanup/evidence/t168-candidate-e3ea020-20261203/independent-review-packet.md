# T168 independent security review packet — candidate e3ea020

## Candidate identity and scope

- Commit: `e3ea020ad9e2610af0a0d21e9754615f0ec18751`
- Tree: `53b4aa7e157181780fe75cd285e9dd16c8838448`
- Branch at freeze: `codex/sec065-t168-remediation`
- Candidate is the exact committed tree above. The current remediation branch may contain later packet/evidence commits; review the frozen commit, not the branch tip.
- The only application/build source difference from candidate `9ff951cd194e9883a97ab763e7f89abd9a3bc3e9` is `app/proguard-rules-diagnostic-vault.pro`. It adds R8 keeps for synthetic instrumentation linkage in `diagnosticRelease`. Ordinary `release` does not load this file. The detailed report identifies the resulting test scope and limitations.

This packet requests a fresh, exact-candidate security review of all 348 crosswalk rows. The older candidate packet and its runtime and heap evidence remain intact at `../t168-candidate-9ff951cd-20261203/`; those remain prior-candidate evidence and do not automatically carry forward. Exact e3 coverage capture and canonical comparison, the diagnostic-release wiring run, and the heap supplement are candidate-bound to e3. Earlier runtime and clipboard lifecycle evidence remains bound to 9ff; the reviewer must decide whether any of it applies, inspect the e3 source delta, and leave unsupported rows unresolved.

## Candidate-bound artifacts

- `t168-candidate-source-inventory-e3ea020.json` — refreshed to e3 commit/tree and extended with the newly introduced diagnostic R8 file; 732 files and 638 usages.
- `t168-independent-review-response-template.csv` — 348 rows, candidate source hashes refreshed from e3, including one new row for the diagnostic R8 seam. Reviewer fields are blank. Of the original source paths, 345 still exist with unchanged contents and two historical source paths remain removed; those rows have blank candidate hashes and must be resolved against the replacement paths and code, not silently passed.
- `crosswalk-summary.json` — records the 348-row refresh, the exact two removed paths, and the candidate-only diagnostic R8 row.
- `candidate-source-delta.md` — identifies the sole app/build source change from 9ff and distinguishes the new e3 coverage result from prior-candidate runtime/heap evidence.
- `coverage-comparison.md`, `candidate-run/`, and `canonical-comparison/` — exact e3 candidate capture and canonical comparison against the published transformed target; comparison-only, not integration acceptance.
- [`heap-api29-api35-20261203/README.md`](heap-api29-api35-20261203/README.md) — ten exact-e3 synthetic heap-audit runs and 40 sanitized checkpoint analyses from the Mi A2/API 29 and API 35 ATD. Raw HPROFs and marker dictionaries remain in the restricted local folder named in its manifest, outside Git. Active-owner reachability was observed; unrooted post-disposal matches remain of unknown origin. This is not evidence of erasure or production R8 behavior.
- [`clipboard-process-termination-api29-api35-20261203/README.md`](clipboard-process-termination-api29-api35-20261203/README.md) — six exact-e3 synthetic clipboard observations on Mi A2/API 29 and Android 15/API 35 ATD. Scheduled cleanup was observed when the process remained available; after ordinary process termination, the synthetic marker remained beyond the deadline on both devices. Force-stop observations remain `Unverified` because no target-app terminal outcome was observable. The isolated packages were subsequently removed from both devices. This is not evidence of production R8 behavior, real-credential handling, or secure erasure.
- `heap-api29-api35-20261203/heap-evidence-row-map.csv` — author-prepared navigation aid linking 15 source rows to exact-e3 synthetic cohorts and run IDs. It makes no reviewer applicability finding or disposition; the reviewer should reject or narrow any proposed link that does not support the row's claim.
- `verify-review-packet.py` — verifies the frozen commit/tree, every refreshed inventory and row source hash, the blank reviewer fields, the removed-path set, both diagnostic reports, exact candidate coverage and comparison decisions, the `:core:bluetooth` proof against the published transformed target tree/inventory/counters, and the heap and clipboard evidence manifest/receipt bindings. `test_coverage_records.py` has positive/negative cases for candidate identity, required-suite skips, failed gates, promotion misuse, altered/incomplete removal provenance, heap-evidence integrity, clipboard candidate/source identity, lifecycle outcomes, and device cleanup.
- [`diagnosticrelease-vault-wiring-20261203/README.md`](diagnosticrelease-vault-wiring-20261203/README.md) — five synthetic `VaultPasskeyWiringTest` cases passed on physical API 29 and API 35 ATD under the minified diagnostic variant.
- The prior candidate evidence and the complete 9ff reviewer context are in `../t168-candidate-9ff951cd-20261203/independent-review-packet.md`. Reviewers should check its bundle manifest before relying on any prior artifact.

## Review instructions

1. Check out commit `e3ea020ad9e2610af0a0d21e9754615f0ec18751`; verify tree `53b4aa7e157181780fe75cd285e9dd16c8838448` and inspect the exact source delta above.
2. Run `python verify-review-packet.py` from this directory. It must report zero errors. Do not modify the response template in place; return a completed copy and hash.
3. Independently reassess every row. Complete all five reviewer fields: assertion adequacy, runtime applicability/evidence, heap applicability/evidence, disposition, and rationale. Explicitly state `Unresolved` if evidence is missing, not exact-candidate, or insufficient.
4. Reassess prior concern areas listed in the 9ff packet: clipboard assertions/process termination; exceptional and cancellation cleanup; Bluetooth exception handling and legacy-module relevance; report attribution; inventory descriptions/source paths; FIDO hmac-secret/signing; Vault deletion; and the removed `:core:bluetooth` treatment.
5. Review the exact e3 coverage capture and canonical comparison in `coverage-comparison.md`, including its comparison-only status and cleanup warning. Review the candidate-bound diagnostic run narrowly and assess the e3 heap supplement row by row, using the row map only for navigation. The e3 heap evidence covers only five synthetic owners on API 29/API 35; prior 9ff runtime evidence remains prior-candidate evidence. Neither establishes production signing/R8, secure erasure, platform/provider/native absence, OEM behavior, or release readiness.
6. Return the completed response CSV and a dated review record naming reviewer/role, exact candidate, overall disposition, rationale, accepted limitations, prior-concern outcomes, and both artifact hashes.

## Current disposition

The e3 candidate capture and canonical comparison pass collection, test, floor, compatibility, and regression gates; the verifier explicitly marks the result comparison-only and not promotion eligible. Ten synthetic heap runs on API 29/API 35 passed, with the limitations in the supplement. The six exact-e3 clipboard observations record scheduled cleanup while the process is available and persistence beyond the deadline after ordinary process termination; force-stop terminal outcomes remain unverified. No e3 reviewer response is recorded in this packet. T168 remains open and unchecked pending the 348-row independent review, reviewer applicability decisions for all runtime/heap/clipboard evidence, and the remaining production/hosted/platform limitations.
