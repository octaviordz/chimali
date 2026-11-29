# T121 independent-review follow-up reconciliation — candidate `e4c64e9`

Date: 2026-11-26  
Candidate commit/tree: `e4c64e947bc9d06740c30068d764570d536a2a39` / `a8acf6c59230d2a6e69de89d35aaba65d08acabc`  
Latest reviewer response: `evidence/t121-boundary-scope-reviewer-response-candidate-e4c64e9-20261126.md` (revised response; SHA-256 `41f6f48e704fe8afad26d5d9b6cfe731b0cdfbb33ec4e1a7b7426d014a47d8b2`)

## Credential-ID correction

The reviewer verified the exact candidate-e4 production/test hashes and the 4/4 JUnit result, then accepted `U-CORE-CREDENTIAL-ID-COMPARE-001` with limitations. That disposition remains in both T121 worklists. The limits remain host-only; no provider/native heap, broader JCA/JIT constant-time, or production-signed release claim is made.

## Twenty-four BND-ERR-001 rows

The reviewer revised the earlier Part 1 response and explicitly superseded its blanket interpretation. The corrected rule requires both an in-scope classification (`CLS-KEY-001..005` or `CLS-VAULT-001`) and a source path to the registered Android Logcat/crash-reporting sink. The row-by-row response concludes that none of the 24 rows meet both conditions:

- 3 rows carry `CLS-VAULT-001` but have no Android diagnostic sink in the reviewed owner source.
- 4 rows call Kermit from `androidMain`, but lack an in-scope key/vault classification.
- 17 rows meet neither condition.

The reviewer therefore accepts all 24 rows with limitation and records `BND-ERR-001` as **Not applicable**, not as a missing mapping. No `BND-ERR-001` IDs are added, and the canonical register is unchanged. The revised response includes each row's source hash prefix, classifications, condition results, applicability, and limits.

This disposition is recorded in `evidence/t121-independent-review-worklist-reconciled-candidate-e4c64e9-20261126.csv` and `evidence/t121-boundary-applicability-review-reconciled-candidate-e4c64e9-20261126.csv`. The original blank-review worklist files remain preserved unchanged. The derived source inventory in the working tree also contains the five corrected candidate source hashes called out in the response; candidate-mode evidence validation will confirm the current artifact pins. The frozen e4 commit's original `source-inventory.json` blob predates those five corrections, so the refreshed inventory remains a derived evidence artifact rather than a change to the candidate source tree.

## Current counts and open status

- Full worklist: 637 `Accept with limitation`, 0 `Needs correction`, 0 `Unable to conclude`.
- Blank-boundary subset: 497 `Accept with limitation`, 0 `Needs correction`.
- Candidate-e4 source code and candidate identity are unchanged by this disposition reconciliation.
- T121 remains open for 348 historical gap-register usages without e4 candidate-bound outcome re-execution, and for unresolved provider/native, platform/OEM, and production-signed release runtime evidence. Reviewer acceptance with limitation does not close those gates.
