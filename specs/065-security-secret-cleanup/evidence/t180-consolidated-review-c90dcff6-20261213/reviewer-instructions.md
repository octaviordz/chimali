# T180 consolidated review — reviewer instructions

## Candidate under review

- Commit: `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`
- Tree: `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`
- Baseline for delta: `8183b9d82ccbdf10c6b9038c3122b7ab11a9538c`
- Canonical inventory commit: `e4c64e947bc9d06740c30068d764570d536a2a39`
- Canonical capture: `2f69a7b6-cbea-4474-8517-26c08c0059a8` (API 35 ATD,
  `TransformedTargetComparisonOnly`, promotion_eligible=false)

Binding proof: `inputs/candidate-binding.json`. Packet inputs are hashed in
`SHA256SUMS.txt`; run `python verify.py` to re-check every file except the
sums file itself.

## What you are reviewing

`review-response-template.csv` has 136 rows:

- **105 `usage_owner_decision` rows** — every `usage_id` with
  `decision_required=true` in the T177 c90 owner decision worklist
  (`inputs/t169-c90-owner-decision-worklist.csv`). Effective dispositions up
  for review: 92 Unresolved, 11 Pending source reassessment, 2 Accepted with
  limitations (decision still required). Source status: 95 unchanged, 6
  changed, 4 still removed.
- **31 `inventory_*` rows** — 25 additions and 6 removals from
  `inputs/t168-inventory-reconciliation-c90dcff6.csv`. Each carries the
  inherited proposal as context only.

The four historical mapping discrepancies are flagged on their usage rows
(`flags=historical_mapping_discrepancy`) rather than duplicated:
`U-APP-DIAGNOSTIC-VAULT-R8-001`, `U-CLIP-OBSERVER-TEST-MANIFEST-001`,
`U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`,
`U-FIDO-HMAC-PROCESSOR-OWNER-001`.

## Evidence available to you

- `mapped_c90_assertions_and_terminal_events` and
  `exact_c90_evidence_paths` come from the T178 (app/core/vault) and T179
  (FIDO2/macrobenchmark) c90-bound maps in `inputs/`. In the self-contained
  transfer package, the sibling directories `../t178-c90-app-core-vault-map-20261213/`
  and `../t179-c90-fido-macrobenchmark-map-20261213/` are included under the
  same `evidence/` parent, so every cited path resolves inside the package
  (including all 183 fido2 host reports and the 27-suite connected report).
- `prior_or_supplemental_evidence` carries T170/T172/T176 supplements,
  prior-candidate (8183b9d) evidence, and explicit applicability limits.
- Known gaps are recorded per row: no c90 diagnostic-variant,
  clipboardAudit-package, iOS, or macrobenchmark execution; `VaultListScreenTest`
  absent from the canonical workload (T170 supplemental only); passkey/dialog
  removals proven by absence plus green build; physical BLE/HID peer, release/R8
  and provider/OS/IME limits everywhere.

## Rules

1. Fill only the six `reviewer_*` columns, in this exact column order:
   `reviewer_disposition`, `reviewer_assertion_adequacy`,
   `reviewer_runtime_applicability_and_evidence`,
   `reviewer_heap_applicability_and_evidence`, `reviewer_limitations`,
   `reviewer_rationale`. Every packet-owned column (everything before
   `question_for_reviewer`, plus `question_for_reviewer` itself) is immutable;
   preserve the CSV column order exactly.
2. Use `Accepted with limitations`, `Unresolved`, `Rejected`, or another
   explicit disposition per row. Group-review or task-level acceptances do not
   transfer to owner rows.
3. For each row state assertion adequacy, runtime applicability, heap
   applicability (or why heap is not applicable), limitations, and rationale.
   Distinguish missing evidence from failed behavior.
4. Do not treat `TransformedTargetComparisonOnly` as release, signing, R8,
   hosted-integration, or production acceptance.
5. Return the completed CSV plus a SHA-256 manifest of your response files.

## Expected response counts

The task requires the final index/backlog/handoff to publish separate counts
for: accepted-with-limitations, confirmed defects, missing evidence, and
external release gates. This template intentionally does not pre-fill any of
those counts — they come from your dispositions.
