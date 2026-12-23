# T188 candidate-aware reconciliation — R11 additive view

The exact-f5 review is recorded as a candidate-specific overlay. No source response, sealed template, or T181/T207 ledger was overwritten. The prior T188 R10 ledger remains intact in `prior-t188-ledger-r10.csv`.

## Method and outcome

The f5 response has 59 Accepted with limitations / 37 Unresolved / 0 Rejected. Joining by `review_item_id` only (never `usage_id`) against R10 yields 19 different rows. The full 96-row view and all conflicts are in the accompanying crosswalk CSVs.

The current checkout at `440009e7017e68c83875e20f07355ad34b4d4b1b` was inspected file-by-file. The 96-row crosswalk hashes each f5-bound source path; the separate paired-host follow-up test is recorded and awaiting its own T188 disposition in `../t188-paired-host-schema-followup-20261217/`. Of the 96 bindings, 79 have source bytes identical to f5, 11 have a different source hash at HEAD, and 6 are absent/removal entries. Current working-copy bytes were separately hashed; the verifier does not silently treat uncommitted changes as committed source.

- Nine rows are f5 Accepted with limitations / R10 Unresolved. Their relevant source hashes are unchanged at current HEAD, and no later candidate-specific disposition appears in the R10 effective view. The bounded f5 acceptance is applied to the current-source view, with the reviewer’s limits retained.
- Ten rows are f5 Unresolved / R10 Accepted with limitations. Nine have explicit later candidate-specific review records in R10; those later records remain the effective bounded disposition, while the f5 unresolved finding is retained as contrary exact-f5 evidence. `USAGE-U-FIDO-PAIRED-HOST-SCHEMA-001` has no later candidate-specific review in R10 and its source is unchanged; the f5 Unresolved decision supersedes the older acceptance for the current-source view.
- The other 77 rows agree between f5 and R10.

The captured-diagnostics row also has a later T188 v7r2 acceptance at `36a1b0d9`, stored in R10 history while `effective_disposition_after_r10` remained stale as Unresolved. The exact packet verifier passes; the commit is an ancestor of the current checkout and the helper/test inputs remain present. The reconciler therefore applies that bounded candidate-specific acceptance. This produces a provisional candidate-aware view of **69 Accepted with limitations / 27 Unresolved**. It is not a replacement of R10 and does not make all 96 rows equivalent: 19 exact-f5/R10 effective-view conflicts remain documented, with later candidate-specific reviews preserved. The two historically rejected implementation rows are accepted with limitations at f5; neighboring API rows remain separate.

## Scope limits and blockers

- T188 remains open: the 27 unresolved current-view rows, unresolved R4 manifest-custody continuity, and remaining task-level criteria are not closed by this response.
- The reviewer assessed retained source and reports; no product suite/device/heap workload was rerun for this response.
- No release, production R8/signing, hosted integration, publication, promotion, live BLE/HID, physical erasure or security-wide acceptance is granted.
- T181 and T207 ledgers are unchanged by this T188-only response. Their previous R10 reconciliations remain at 65/18 for T181 and 92/44 for T207, each under its own criteria.

See `t188-f5-r10-crosswalk-r11.csv` for the 19 differences and disposition reasoning, and `t188-f5-current-source-crosswalk-r11.csv` for all 96 source hashes/statuses.

## Current checkout refresh

On 2026-12-17 the crosswalk and evidence-directory manifest were refreshed at HEAD c3116e95f388b7ce0d68b2e5bf601cec8b851841 (tree 9b1c1572dc87918a393752a127b42145f4f147df): 79 source paths have bytes matching f5, 11 differ, and six are absent/removal paths. The candidate-aware R11 disposition tally remains 69 Accepted with limitations / 27 Unresolved. The new repository-flow ownership test is recorded separately in t188-legacy-repository-flow-ownership-followup-c3116e95-20261217/ and remains pending independent T188 review; it is not prematurely applied to this crosswalk.
## R11 unresolved-row follow-up

The exact-f5 unresolved set contains 37 rows. The row-level R11 reconciliation is in t188-f5-unresolved-reconciliation-r11.csv, with a narrative summary in t188-f5-unresolved-reconciliation-r11.md. Ten rows have later candidate-specific accepted-with-limitations decisions; 27 remain unresolved. A separate verifier checks exact membership, the 10/27 split and all 17 later candidate/tree pairs recorded across the R10 ledger. These overlays do not change the exact-f5 response.