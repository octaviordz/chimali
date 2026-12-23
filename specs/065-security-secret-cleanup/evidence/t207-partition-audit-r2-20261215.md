# T207 source-partition audit — revision 2 (2026-12-15)

## Purpose

This audit checks the source row sets behind the 136-ID T207 r1 ledger against
the preserved response files. It clarifies how T186 R2/R3 rows relate to the
later T204 R4 response, so the reconciliation is not mistaken for a simple sum
of every historical response row.

## Inputs

- `t180-independent-review-response-c90dcff6-20261213/review-response-completed.csv`
- `t188-independent-review-response-c90dcff6-20261214/review-response-completed.csv`
- `t186-reviewer-response-c90dcff6-20261213/R2.csv` and `R3.csv`
- `t206-r4-response-verification-20261213/r4-review-response.csv`
- `t181-unresolved-review-triage-20261213/t181-tracking.csv`
- `t207-current-136id-reconciliation-r1-20261214/t207-current-136id-ledger.csv`
- `t206-t207-independent-response-verification-r2-20261215/207-current-136id-ledger-r2.csv`

## Reconciliation

| Source set | Rows | Treatment in T207 |
| --- | ---: | --- |
| T188 completed response | 96 | All 96 rows are in the ledger as `T188 96-row response`. |
| T204 R4 completed response | 12 | All 12 rows are in the ledger as `T204 R4 response`. |
| T186 R2/R3 accepted rows | 24 | All 24 accepted rows are in the ledger as `T186 R2/R3 response`. |
| T181 focused removal reassessment | 4 | All four rows are in the ledger as `T181 focused removal reassessment`; the tracking CSV has exactly four accepted-with-limitations rows. |

The raw T186 R2/R3 responses contain 36 rows: 24 `Accepted with limitations`
and 12 `Unresolved`. Those 12 unresolved IDs are the same 12 IDs later
answered by T204 R4 (eight accepted with limitations and four unresolved).
They are historical T186 response records, not additional unique review items.
Thus the four disjoint current-source partitions total 96 + 12 + 24 + 4 =
136; adding all 36 raw R2/R3 rows would double-count the 12 R4 IDs.

## Checks performed

- T188, R4, R2, R3, and T181 focused-removal source files were parsed by
  `review_item_id`; no duplicate IDs occur within any source file.
- The 24 T186 accepted IDs exactly match the 24 IDs assigned to the T186
  source partition in the T207 r1 ledger.
- The 12 T186 unresolved IDs exactly match the 12 T204 R4 IDs. R4's eight
  accepted and four unresolved decisions are the later dispositions for these
  IDs.
- The 96 T188 IDs, 12 R4 IDs, 24 T186 accepted IDs, and 4 T181 focused-removal
  IDs are pairwise disjoint and their union exactly equals the 136 unique IDs
  in both T207 r1 and r2 ledgers. No ledger IDs are missing or extra.
- The T181 focused-removal set matches the four accepted-with-limitations rows
  in `t181-tracking.csv`.
- T207 r2 preserves the 136-ID membership and overlays only the two verified
  candidate-specific T188 reassessments recorded in the T206 r2 evidence.

## Limits and status

This is a source-set and membership audit. It does not re-perform the security
reviews, change any reviewer disposition, or close T189, T168, or T181. The
historical T188 packet-owned fields remain bound to c90; the two later
candidate-specific dispositions are represented only in the separate overlay.
Target publication, canonical comparison review, release, production, hosted
integration, and promotion remain separate gates.

