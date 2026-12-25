# T188 independent reviewer instructions

## Assignment
Complete the 96-row T188 reassessment for the exact candidate below. This is a candidate-bound independent security review, not release approval.

- Candidate commit: `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`
- Candidate tree: `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`
- Scope template: `review-response-template.csv` (96 rows)
- Unique scope key: `review_item_id` — do not use `usage_id` as the unique key. Some inventory rows share a `usage_id` with a distinct owner row and must each receive their own disposition.

## Why this is a 96-row review
The sealed T185 ledger contains 136 review items. T188 covers exactly these disjoint partitions:

- 22 `accepted_owner` items: independently reassess prior owner acceptances; begin with `U-APP-FIDO-LOG-ORDER-001` and verify startup order and the actual assertions.
- 31 `accepted_inventory` items: 25 additions and 6 removals. Check Git history/presence, canonical ownership, the security meaning of the mapping, and replacement contracts. Path presence or absence alone does not prove the security claim.
- 39 `precondition_gap` items: inspect each recorded run and its actual unmet precondition. Keep environment/harness skips separate from product behavior and leave unsupported claims unresolved.
- 4 `external_gate` items: disposition each gate on its own evidence and name the external evidence or approval still required.

The remaining 40 ledger items are outside T188: 24 owner rows already accepted with limitations in R2/R3, 12 owner rows reviewed separately in T204 R4, and 4 focused removal decisions already reviewed. Do not duplicate or replace those decisions. T204 R4 is recorded at `evidence/t206-r4-response-verification-20261213/`; its 12 rows and response hash are in that verification record. T188 remains separate.

Historical mapping discrepancies are annotations, not extra rows. The HMAC owner row `U-FIDO-HMAC-PROCESSOR-OWNER-001` is one of T188's four external-gate items and must be reassessed as scoped. For diagnostic-vault and credential-list benchmark IDs, review any T188 `inventory_addition` item by its own `review_item_id`; the owner decision for the matching usage ID belongs to T204 R4. Do not duplicate the R4 owner decision. The clipboard observer manifest owner decision also belongs to R4, not T188.

## Evidence package and sealed source records
Use the self-contained T180 evidence package for source, test, runtime and heap context:

- `D:\temp\t180-review-package-c90dcff6-20261213-v3.zip`
- Expected SHA-256: `2669d40fa3f00cee41e386f1f4df967b22caa9275ca70057ef85d1407e088fab`
- T180 packet verifier: `specs/065-security-secret-cleanup/evidence/t180-consolidated-review-c90dcff6-20261213/verify.py`
- Canonical review context and row maps: the T180 packet and its T178/T179 evidence maps.
- T185 exact partition ledger: `specs/065-security-secret-cleanup/evidence/t185-136id-reconciliation-ledger-20261213/t185-136id-ledger.csv`.
- T204 R4 disposition record: `specs/065-security-secret-cleanup/evidence/t206-r4-response-verification-20261213/`.

Verify the T180 transfer archive hash before relying on it. Preserve the original T180 packet, T185 ledger, T204 response, and this blank template. Do not edit any sealed source file. The template is a T188-specific projection of the T180 packet, not a replacement for it.

## Row-by-row review method
For every `review_item_id`:

1. Read the claimed boundary, source status, prior disposition, mapped assertions, evidence paths, prior evidence, limits, and reviewer question.
2. Verify the cited source/test/evidence applies to this exact c90 candidate and supports the specific claim. Distinguish host tests, device tests, heap evidence, source structure, and inventory evidence.
3. Assess assertion adequacy and terminal behavior. For heap applicability, cite candidate-bound heap evidence or state why the claim does not concern retained sensitive objects; a runtime test alone is not heap evidence.
4. Record limitations and a row-specific rationale. Distinguish missing evidence, an unmet environmental precondition, an observed harness failure, and an observed product defect.
5. Use `Accepted with limitations` only for the narrow claim actually supported. Use `Unresolved` where evidence is missing or ambiguous. If a product defect is confirmed, document the direct evidence and use an explicit disposition such as `Rejected`; do not hide it among evidence gaps.

Review the four historical mapping discrepancies wherever they occur in the assigned scope, while respecting the T204/T188 separation above. In particular, do not treat the AGP 9.5.1 transformed-target comparison as a normal main build, release signing, production R8, hosted integration, or release acceptance. Candidate comparison remains `promotion_eligible=false` and integration remains `Unverified`.

## Response format and immutability
Return the completed `review-response-template.csv` as `review-response-completed.csv`. Fill only the six final `reviewer_*` fields, keeping column order and all packet-owned values exactly unchanged:

- `reviewer_disposition`
- `reviewer_assertion_adequacy`
- `reviewer_runtime_applicability_and_evidence`
- `reviewer_heap_applicability_and_evidence`
- `reviewer_limitations`
- `reviewer_rationale`

Populate all six fields for all 96 rows. Cite exact file paths, test/report names, row IDs, run IDs, and relevant outcomes. Do not infer acceptance from group-level results. Keep inventory addition/removal decisions distinct from owner decisions even when `usage_id` repeats.

Return these artifacts in a new sibling folder; leave the sealed handoff and template untouched:

1. `review-response-completed.csv`
2. `review-disposition.md` with reviewer identity/role, date, exact candidate/tree, overall status, row tally, confirmed defects, unresolved evidence, external gates and limitations
3. `SHA256SUMS.txt` covering every returned response file (not itself)

The review disposition must say whether T188 is complete or still pending. Report row counts by the T188 partitions as well as accepted-with-limitations, unresolved, and confirmed defects. T188 dispositions do not grant release or production acceptance. T189 will validate the completed response and reconcile all 136 review items only after this response and T204 R4 are independently verified.
