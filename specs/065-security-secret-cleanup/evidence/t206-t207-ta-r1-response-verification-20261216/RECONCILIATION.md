# T207 additive reconciliation — T.A. consolidated R1

The reviewer response is recorded as a candidate-specific overlay. The prior R9/R8 source ledgers remain unchanged. Full additive ledgers are in `t181-ledger-r10.csv`, `t188-ledger-r10.csv` and `t207-ledger-r10.csv`; `decision-ledger-r10.csv` preserves the 29 authoritative decisions, and `t234-rerun-addendum-r10.csv` preserves the separate candidate-I supplement.

## Effective unique-row counts

| Register | Prior accepted with limitations | Prior unresolved | Newly accepted rows | Current accepted with limitations | Current unresolved |
|---|---:|---:|---:|---:|---:|
| T181 (83 rows) | 55 | 28 | 10 | 65 | 18 |
| T188 (96 rows) | 52 | 44 | 8 | 60 | 36 |
| T207 (136 unique IDs) | 89 | 47 | 3 | 92 | 44 |

The remaining 4 T181, 3 T188 and 1 T207 decisions reaffirm rows already accepted in those latest views; they remain recorded at their exact candidate identities and do not inflate unique-row counts. In particular, T207's CTAP response-builder row was already accepted in its effective R8 overlay, so T235's additional `0be6f33c` decision is preserved without a second increment.

The original three T234 decisions apply to candidate `3e25fec8` and change one row in each register from Unresolved to Accepted with limitations. The separate three-decision T234 rerun assessment applies to candidate `0be6f33c`; it strengthens evidence for the same row but is not counted as another register row.

## Task assessment

The decision criteria of T222, T223, T224, T225 and T227–T235 are met by this response, subject to the recorded scopes and limits. T224's two search-use-case decisions are included under the T225 response and are not duplicated. The 12 R4 mirror rows and the separate T224 reference CSV do not add decisions. T226 was already complete and remains so.

These are review-request task completions only. They do not close T181, T188 or T207. T188 still lacks the requested complete independent 96-row response for exact candidate `f5c86b1d`; the later candidate overlays do not substitute for it. The T188 R4 digest continuity issue remains unresolved and documented in `t188-independent-review-context-t237-20261217/README.md`.

## Limits and outstanding gates

- T181 has 18 unresolved rows; unavailable iOS, physical BLE/HID peers, Android platform and production/release evidence remain explicit.
- T188 has 36 unresolved rows in its additive view and still awaits the full exact-f5 96-row reassessment.
- T207 has 44 unresolved unique IDs after this additive review; its complete reconciliation criteria and external gates remain separate.
- T168 and T189 remain open. T189's corrected comparison/publication gates are separate from these decisions.
- Reviewer execution did not include a clean rebuild or Gradle rerun. Candidate-specific product test claims remain limited to retained evidence identified in each packet.
- No acceptance is granted for production, release, R8/signing, hosted integration, publication, promotion or physical erasure.
