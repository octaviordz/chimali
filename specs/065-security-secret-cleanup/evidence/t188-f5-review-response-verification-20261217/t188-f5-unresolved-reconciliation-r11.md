# Reconciliation of the 37 exact-f5 unresolved rows — R11

Input: the verified exact-f5 reviewer response and the 96-row R10 effective ledger. The full row-level comparison is t188-f5-unresolved-reconciliation-r11.csv; each row preserves the exact review item ID, f5 source binding, current source status, R10 disposition and later candidate references.

## Results

- Exact f5 response: 37 Unresolved, 59 Accepted with limitations, 0 Rejected.
- Of the 37 f5 Unresolved rows, 10 have later candidate-specific R10 dispositions of Accepted with limitations; those are retained only with their later candidate identities and do not rewrite the f5 findings.
- The other 27 remain Unresolved in the candidate-aware current view.
- The six removed inventory paths remain unresolved; absence alone is not replacement-contract evidence.
- Distinct later candidate commit/tree pairs recorded across the 96-row R10 ledger were checked during this reconciliation; each resolves to the recorded Git tree. Seventeen pairs were checked and passed.
- Current-source status at HEAD c3116e95f388b7ce0d68b2e5bf601cec8b851841: 79 source bindings match f5, 11 changed, six absent/removal.

## Ten later candidate-scoped acceptances among the f5 unresolved set

Biometric prompt identity boundary (3e25fec8); Bouncy Castle loader diagnostics (0479fb54); captured diagnostics helper (36a1b0d9); FIDO database schema (4d986988); HMAC processor/replacement scope (a1e48ff3); legacy service implementation (3bd71ccc); MakeCredential result owner (eaef3145, following earlier candidate reviews); reset handler (eaef3145); test credential-ID buffer cleanup (140a4110); and user-consent repository API (eaef3145).

These are candidate-specific overlays. The T188 f5 dispositions remain Unresolved for these rows; the R10 row-level response, candidate/tree references and rationale govern the later bounded acceptance. In particular, a later accepted row does not assert production release readiness or fill unrelated runtime/heap/hosted gates.

## Current unresolved rows

The CSV identifies all 27 still-open IDs and their current evidence basis. They include the four external/platform gates, BLE/device prerequisites, credential rendering and list/label UI boundaries, paired-host rows awaiting later review, the separate legacy repository/service API rows, reset and consent adjacent boundaries, benchmark inventory mapping, and the six removed inventory paths.

## Limits

This is a cross-candidate disposition reconciliation, not a new security review or workload run. The later decisions are not carried backward to f5. T188 remains open; R4 manifest custody continuity remains unresolved. T181, T189 and T207 are separate. No production, release, integration, publication or promotion acceptance is granted.