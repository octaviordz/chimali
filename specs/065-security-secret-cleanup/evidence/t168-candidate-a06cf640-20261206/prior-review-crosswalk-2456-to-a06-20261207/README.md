# Prior review comparison aid — `2456a225` to `a06cf640`

This navigation aid compares the independent response for candidate `2456a2254ef597ccd63e5e34af9626a04c869720` with the blank response template for candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f`.

The two artifacts contain the same 348 usage IDs. The first comparison found one candidate source-hash change. Since then, the a06 template was reconciled to its candidate-bound inventory: 25 rows now have audited inventory rationale/status/evidence-reference corrections, including the exact-source API 29/API 35 LocalProfile supplement. The regenerated crosswalk therefore shows 26 rows with packet-owned differences (25 inventory corrections plus the `candidate_source_sha256` change for `U-APP-MNEMONIC-LEAK-TEST-001`) and 322 rows with no packet-owned differences. The CSV shows each earlier disposition only as historical context; every row explicitly requires a fresh a06 assessment. It does not copy any reviewer assertion, rationale, evidence judgment, or disposition into the a06 template.

Run `python verify-prior-review-crosswalk.py` from this directory to verify the old response digest, both candidate identities, all 348 row mappings, packet-owned field comparison, current blank reviewer fields, and the crosswalk checksums.
