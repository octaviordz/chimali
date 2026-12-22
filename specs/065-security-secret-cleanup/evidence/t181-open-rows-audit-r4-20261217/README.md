# T181 open-row status audit — R4 current view

This is a convenience extract of the 36 rows whose `effective_disposition_after_overlay` is `Unresolved` in the preserved R4 current view. It does not alter the source ledger, add or change dispositions, or claim task completion. The full source contains 83 T181 rows: 47 effective Accepted with limitations and 36 Unresolved.

Source SHA-256 is recorded in `audit-summary.json`. `t181-open-rows-r4.csv` preserves the original columns for the selected rows. Use the full R4 verifier at `../t206-t207-v7-review-verification-r4-20261216/verify_r4.py` before relying on this extract.

The gap categories identify different evidence needs; `row_specific_runtime_path_unproven` does not mean no evidence exists, only that the current register did not accept it as sufficient for that row. Do not infer that prior T188 decisions transfer to T181.
