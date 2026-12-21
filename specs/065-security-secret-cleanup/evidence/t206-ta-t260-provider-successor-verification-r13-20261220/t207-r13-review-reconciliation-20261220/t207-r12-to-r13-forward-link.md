# T207 R12 to R13 forward link

This sidecar is a discoverability pointer; it does not edit, replace, or reinterpret the sealed R12 ledger.

- Preserved R12 ledger: `evidence/t207-current-136id-reconciliation-r1-20261214/t207-current-136id-ledger.csv`.
- Exact canonical row: `review_item_id=USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001` (line 67 in the preserved CSV; historical disposition remains `Unresolved`).
- Additive R13 candidate-specific mapping record: `../t207-candidate-specific-overlay-r13.csv` and `../t207-mapping-crosswalk-r13.csv`.
- R13 independent reviewer response and verification: `TA-response-verification.md` and the sibling `review-response.csv` / `rationale.md` in this directory.
- Active candidate: `0083f39dbed8e97ce46216a518c3b9829a1fa10d` / tree `8c2c7f96c1785a25970fbe778199ecb56476cfd0`.
- Historical failed candidate: `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.

Both candidate-specific mapping assessments are **Accepted with limitations** for the R13 mapping correction only. The historical R12 status remains Unresolved for the underlying T207 row. DEX counts and the 17-class result remain unverified; telemetry remains Unverified. No T181 or T260 disposition transfers from this mapping review.

The R13 reviewer packet ZIP and the exact R13 crosswalk/overlay reviewed by T. A. are preserved unchanged. This pointer and response receipt are additive. The v4 test overlay is separately identified and hashed in `TA-response-verification.md`.
