# T188 additive current-source reconciliation R15

R15 corrects one omission in the R14 current-source view: the T206-verified, eligible T. A. decision for `USAGE-U-FIDO-PAIRED-HOST-SCHEMA-001` was not applied in R14. This record is additive. R13 and R14 source files and reviewer responses remain preserved.

The reviewed candidate is `440009e7017e68c83875e20f07355ad34b4d4b1b` / tree `a24825adf4232d35f269575484993177be9f0d91`. The current source candidate is `8c8dddd564f032ef61031989234a6e0c58d6c09c` / tree `391f12006850df34403c5d6e980af4f2251a96dc`. `PairedDevice.sq` is byte-identical by Git blob (`fcc6b7cdd30591f84ec5e55e9af8bd035b389bfa`) and the reviewed commit is an ancestor of current HEAD. The source disposition therefore applies to the same source file at current HEAD.

T206's combined response and eligibility addendum verifiers pass. The row's disposition is `Accepted with limitations`, reviewer T. A., dated 2026-12-17, eligible after intake verification. The scope is logical schema deletion and its JVM JDBC test only. Android storage, WAL/page/physical erasure, current-binary equivalence and device behavior are not claimed.

`r14-source.csv` is an exact byte copy of the R14 output (SHA-256 `0878fa4223bd3bf2cb66bb04213601dd2b97262b7b291a1c8acdb89f8facb431`). R15 preserves every R14 field and adds `r15_effective_disposition` / `r15_basis`; only this row changes from `Unresolved` to `Accepted with limitations`. The resulting 96-row tally is 85 Accepted with limitations, 11 Unresolved, 0 Rejected. R14's historical 84/12 result remains unchanged.

Rebuild from the repository root with `python specs/065-security-secret-cleanup/evidence/t188-current-source-reconciliation-r15-20261218/reconcile_r15.py`. Verify independently with `python .../verify_r15.py`. The R15 ledger remains a candidate-aware source overlay, not a new full review, binary rerun, production or release assessment. T188 remains open.
