# T178 — c90-bound app/core/vault evidence and assertion map

Candidate binding: commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`,
tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2` (see
`c90-packet/candidate-binding.json` and `c90-packet/assessment/decision.md`).

This artifact maps evidence for the Feature 065 historical unresolved/pending
owner rows under `app/`, `core/`, and `feature/vault/`, plus the c90-affected
rows identified by the T177 reconciliation. It **does not change any
disposition**: `t178_disposition_effect` is `preserved:<effective_disposition>`
for every row and `next_action` only describes what independent review still
owes.

## Contents

- `t178-c90-app-core-vault-row-map.csv` — 46 rows: 38 historical rows
  (16 app + 11 core + 11 vault), 7 c90-affected rows (prior
  `Accepted with limitations` now `Pending source reassessment`), and 1
  related-evidence row (`U-PREF-DATASTORE-001`, `decision_required=false`).
- `generate-row-map.py` — regenerates the CSV from the T177 worklist plus the
  hand-mapped assertion/evidence fields. Run from this directory:
  `python generate-row-map.py`.
- `c90-packet/` — curated subset of the canonical c90 candidate-review packet:
  binding/assessment/removal proof, `successful-run/summary.md`, runtime docs,
  and the specific host/device test reports cited by the map.
- `supplements/` — c90-bound supplemental evidence: T170 vault-copy device
  runs, T172 vault heap checkpoints (16 HPROFs), T170/T176 process-interruption
  review responses, the c90 candidate review response, and the 8183 clipboard
  audit review.
- `prior-8183/` — T174 diagnostic-test manifest and selected variant/host
  reports plus the diagnostic-boundary and unresolved-source index CSVs.

## Row-set derivation

Rows come from `../t169-c90dcff6-20261212/t169-c90-owner-decision-worklist.csv`
filtered to `decision_required=true` under `app/`, `core/`, `feature/vault/`
(45 rows), plus `U-PREF-DATASTORE-001` from
`../t169-c90dcff6-20261212/t168-owner-reconciliation-c90dcff6.csv` as related
evidence. `t178_group` is `historical-<module>` when the prior disposition is
`Unresolved` or `Pending source reassessment` (38 rows), `c90-affected` for the
7 rows whose prior acceptance is pending c90 source reassessment, and
`related-evidence` for the non-decision row.

## Explicitly assessed named rows

- `U-APP-PROCESS-RESTART-TEST-001` — canonical c90 connected
  `ProductionAppProcessRestartTest` 2/2 plus T176 build-bound `am kill` /
  `am force-stop` interruption evidence (`process-evidence/` JSONs under
  `../t170-process-c90dcff6-20261213/`). Independent T176 review accepted with
  limitations: the synthetic sensitive marker is retained past the 30 s
  deadline and no app cleanup receipt is observed, which is expected because
  process death bypasses app cleanup. Disposition stays
  `Pending source reassessment`.
- `U-VAULT-LIST-RENDERING-TEST-001` — T170 c90-bound
  `VaultListScreenTest#passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds`
  1/1 on API 29 (MetadataConfirmed → ClearRequestSubmitted ~30 s → observer
  absent) and 1/1 on API 35 with sharing on (`SkippedReplaced` → observer
  replaced). **Gap:** `VaultListScreenTest` did not run in the canonical c90
  capture — feature:vault device tests are not in the canonical workload; only
  the T170 supplemental covers it.

## Known evidence gaps recorded in the map

- No c90-bound execution for the diagnosticDebug/diagnosticRelease/overlay
  source sets, the clipboardAudit/clipboardAuditMinified packages, or iOS
  sources; those rows carry unchanged source hashes plus prior 8183 evidence
  and are marked as gaps rather than self-accepted.
- The three still-removed core Passkey API rows are proven by absence plus a
  green c90 build/test matrix; no dedicated "no references" artifact is bound
  to c90 in this packet.
- `HdkTypesOwnershipTest.kt` has no canonical-mapping entry and was not
  auto-added anywhere.

## Verification

- `python generate-row-map.py` regenerates the CSV deterministically from the
  T177 worklist.
- Evidence paths in `exact_c90_evidence_paths` /
  `prior_or_supplemental_evidence` are relative to this directory (or `../`
  for the T169/T170 sibling evidence dirs); descriptive text is marked
  `external:` or `prior review` where the artifact lives outside the worktree.
