# T188 exact-f5 reviewer response verification and reconciliation

This evidence folder preserves the reviewer response for all 96 rows against f5 commit `f5c86b1db57df8926b6a335992ea84c9892f01bf` / tree `303f346161f123c3e049d6f963188371db17a76b`.

Start with `T206-VERIFICATION.md` and `RECONCILIATION.md`. `T188-f5-TA.zip` is the reviewer’s original archive; its payload files were copied without changes. `sealed-review-response-template.csv` is the original blank f5 template; `prior-t188-ledger-r10.csv` is a frozen input copy. The R10 source ledger under the earlier R1 verification directory remains unchanged.

Key outputs:

- `review-response-completed.csv`: reviewer’s 96-row response.
- `f5-bindings.csv`: exact candidate and source bindings.
- `t188-f5-exact-response-r11.csv`: response joined with candidate bindings by `review_item_id`.
- `t188-f5-r10-crosswalk-r11.csv`: 19 differences against prior R10 effective dispositions.
- `t188-f5-current-source-crosswalk-r11.csv`: all 96 source hashes against current checkout `5e507937` and working copy.
- `t188-candidate-aware-effective-r11.csv`: provisional additive current view; does not overwrite R10. The 96-row source crosswalk was refreshed at current head `440009e7`; the paired-host schema test-only supplement is separately awaiting T188 review.
- `verify_t188_f5.py`: reproducible verifier and manifest checker.

Do not amend the reviewer archive, original c90 response, sealed template or R10 source ledger. T188 remains open.

## R11 unresolved-row follow-up

The exact-f5 unresolved set contains 37 rows. The row-level R11 reconciliation is in t188-f5-unresolved-reconciliation-r11.csv, with a narrative summary in t188-f5-unresolved-reconciliation-r11.md. Ten rows have later candidate-specific accepted-with-limitations decisions; 27 remain unresolved. A separate verifier checks exact membership, the 10/27 split and all 17 later candidate/tree pairs recorded across the R10 ledger. These overlays do not change the exact-f5 response.