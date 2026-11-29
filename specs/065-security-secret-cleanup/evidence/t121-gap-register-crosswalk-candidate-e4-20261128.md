# T121 historical gap-register crosswalk — candidate e4

## Reconciliation result

The original 3b historical outcome-gap register contains **348 unique usage IDs**. All 348 are present in the candidate-e4 reconciled 637-row independent-review worklist. In that current worklist, **347 rows still explicitly state that candidate-e4 outcome re-execution is required**. One row no longer carries that re-execution requirement:

- `U-CORE-CREDENTIAL-ID-COMPARE-001` (`SEC065-CORE-011`) has exact candidate-e4 production/test hashes, a candidate-bound 4/4 host test result, and an independent `Accept with limitation` disposition. Its revised assertion covers equal padded/unpadded IDs, byte and length mismatches, maximum valid ID length, and decoded temporary-array clearing on normal and exceptional callback completion.
- Its remaining limits are explicit: provider/native copies, production-signed runtime, heap/process lifetime, and JCA/JIT constant-time behavior are unverified. The accepted row does not close those broader retention and runtime questions.

The row-by-row crosswalk is `evidence/t121-gap-register-crosswalk-candidate-e4-20261128.csv` (SHA-256 `495043b5d7b0424ea29f9c8ade0572e2c5f851710ce0d97ead6d870e9b7ec7b2`). It retains the original usage ID, exact e4 source hash, reviewer disposition, current outcome-gap text, and the reconciliation category for each of the 348 rows.

## Verification inputs

- Candidate: `e4c64e947bc9d06740c30068d764570d536a2a39` / tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`.
- Original gap register: `evidence/owner-outcome-gap-register-candidate-3b349c-20261122.md` (SHA-256 `1a8bb93adb91bda5d81a634be54b008e06b23cbfcf34de197035e0f8fef17eb8`).
- Reconciled e4 review worklist: `evidence/t121-independent-review-worklist-reconciled-candidate-e4c64e9-20261126.csv` (SHA-256 `ccb66881edb0dc7ed7cf4deec5481968b838b99bba525c2a42bfc69a6077cca3`).
- Candidate-bound credential-ID verification: `evidence/t121-candidate-e4-credential-id-verification-20261126/verification.md` (SHA-256 `f16112382c5b62cc8899c084731c2430e93f941ec62436c7be34690012355557`).
- Reviewer follow-up reconciliation: `evidence/t121-followup-review-reconciliation-candidate-e4c64e9-20261126.md` (SHA-256 `a9de305d3e643208765dc3f69eeac4a1e7e6ceb61d46dcc2dc0617d9034cad60`).

The count was derived by intersecting the 348 unique IDs in the original Markdown register with the reconciled worklist, then counting rows whose current `uncovered_outcomes_or_runtime_gaps` still names the historical register as requiring e4 execution. The input worklist contains 637 unique rows; no original gap ID is missing. This is a reconciliation of existing candidate-bound evidence, not new product execution or a new independent review.

## Current T121 status

The open re-execution subcount is **347 of the original 348**. T121 remains unchecked. The 347 remaining usages need candidate-bound outcome evidence or explicit disposition, and provider/native retention, platform/OEM behavior, and production-signed runtime remain open where applicable. Earlier dated reports retain their original 348-row snapshot; this addendum corrects the current unresolved count after the credential-ID reviewer follow-up.
