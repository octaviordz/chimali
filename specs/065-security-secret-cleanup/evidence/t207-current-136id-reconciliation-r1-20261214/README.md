# T207 current 136-row reconciliation — revision 1 (2026-12-14)

## Exact union

Joined the preserved T185 136-row ID universe to these distinct decision sources:

- T188: 96 rows (44 Accepted with limitations, 50 Unresolved, 2 Rejected).
- T204 R4: 12 rows (8 Accepted with limitations, 4 Unresolved).
- Retained T186 R2/R3 decisions: 24 Accepted with limitations.
- T181 focused removal decisions: 4 Accepted with limitations.

The four partitions are disjoint and union exactly to 136 unique eview_item_ids, matching the T185 ID universe: 96 + 12 + 24 + 4 = 136. The ledger retains the original T180 disposition and the source of each current disposition. The rejected T188 decisions are reported as defects, not hidden under unresolved/missing evidence.

## Current disposition tally

Accepted with limitations: 80 Rejected: 2 Unresolved: 54

Total: 136. In aggregate this is 80 Accepted with limitations, 54 Unresolved, 2 Rejected. This is a review reconciliation, not release approval.

## T181 83-row subset

The separately recalculated T181 view overlays the 43 T188 decisions that match T181 eview_item_ids onto the prior T181 tracking revision and R4 decisions.

Accepted with limitations: 45 Rejected: 2 Unresolved: 36

Total: 83. T181 remains open: the two rejected findings require remediation and candidate-bound reassessment; 36 rows remain Unresolved. Independent device and release gates from T181 are still open.

## T168 / T181 assessment

- T168 remains open. The c90 comparison is TransformedTargetComparisonOnly, promotion-ineligible and integration Unverified; the two T188 confirmed defects are now under remediation, but the patch is uncommitted and has not been captured or independently reviewed on a refreshed candidate. Release/security gates remain ungranted.
- T181 remains open under its own criteria: this ledger closes neither the 36 unresolved rows nor physical BLE/HID, provider/OS/IME, iOS, heap, production signing/R8, hosted integration, and other runtime gates.

## Inputs and limits

Inputs are the T188 response verified in 	206-t188-response-verification-20261214/, T204 response and tracking in 	206-r4-response-verification-20261213/, T186 R2/R3 response CSVs, the T181 four-removal response, and the T185 base ledger. Original response directories and frozen tracking files are unchanged. This revision records existing reviewer decisions only; it does not make new reviewer decisions or grant production acceptance.
