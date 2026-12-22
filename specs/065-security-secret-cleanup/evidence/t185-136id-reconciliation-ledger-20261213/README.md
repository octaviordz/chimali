# T185 — 136-ID reconciliation ledger (2026-12-13)

Builds the Phase-33 reconciliation ledger joining the **sealed T180
independent-review response** (`t180-independent-review-response-c90dcff6-20261213/review-response-completed.csv`,
136 rows, manifest-verified) with the **T181 tracking CSV**
(`t181-unresolved-review-triage-20261213/t181-tracking.csv`, 83 unresolved
usage-owner rows). Regenerate with `python generate-ledger.py`.

## Partitions (verified disjoint, exact union)

### Original reviewer acceptances — 53 rows

| Partition | Count | Composition |
|---|---|---|
| `accepted_owner` | 22 | `usage_owner_decision` rows accepted with limitations |
| `accepted_inventory` | 31 | 25 `inventory_addition` + 6 `inventory_removal` records |

### Original reviewer Unresolved — 83 rows (all `usage_owner_decision`)

| Partition | Count | Meaning |
|---|---|---|
| `focused_removal_decision` | 4 | Removal rows later accepted with limitations (2026-12-13 reassessment; limits attached per row) |
| `r2` | 20 | Rows in the sealed R2 packet awaiting reviewer response |
| `r3` | 16 | Rows in the sealed R3 packet awaiting reviewer response |
| `precondition_gap` | 39 | `open_run_recorded_preconditions_unmet` — row-specific runtime path unproven / physical BLE peer |
| `external_gate` | 4 | iOS ×2, physical BLE/HID peer, provider/OS/IME |

4 + 20 + 16 + 39 + 4 = **83** — disjoint sets, exact union with the response
Unresolved set. The 53 + 83 = 136 response rows are fully covered.

## ID handling

- `review_item_id` is the full packet ID (`USAGE-…` prefix for owner rows);
  `usage_id` is the bare owner ID used by `r3-row-crosswalk.csv` and tracking.
- Inventory records keep their own `record_type`/`record_id`; `usage_id` may
  repeat across inventory records and is **not** unique — join on
  `review_item_id`/`record_id` for inventory rows.
- The four `focused_removal_decision` rows carry the reviewer-accepted
  limitations verbatim-summary in `notes` (scoped removal claims only; no proof
  against reflection-constructed names, generated artifacts, untested variants,
  release/R8, heap/provider cleanup) and cite
  `reviewer-response-20261213-removal-rows.md`.

## Scope notes

- This ledger **reconciles** dispositions; it does not upgrade any row. R2/R3
  responses (T186), owner/inventory reassessment (T188), and final
  reconciliation (T189) are separate steps. T168 and T181 remain open.
- `original_reviewer_disposition` preserves the T180 response value;
  `tracking_review_status`/`tracking_disposition` reflect the current T181
  tracking state at ledger build time.
