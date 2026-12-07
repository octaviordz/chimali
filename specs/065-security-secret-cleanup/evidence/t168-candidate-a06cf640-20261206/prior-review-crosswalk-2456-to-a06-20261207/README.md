# Prior review comparison aid — `2456a225` to `a06cf640`

This navigation aid compares the independent response for candidate `2456a2254ef597ccd63e5e34af9626a04c869720` with the blank response template for candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f`.

The two artifacts contain the same 348 usage IDs. Comparison of the 29 packet-owned fields finds 347 rows byte-for-byte identical and one changed field: `candidate_source_sha256` for `U-APP-MNEMONIC-LEAK-TEST-001` (`LeakCanaryMnemonicOwnerTest.kt`). The separate candidate delta describes the changed test behavior and the second fixture-source change. The CSV shows each earlier disposition only as historical context; every row explicitly requires a fresh a06 assessment. It does not copy any reviewer assertion, rationale, evidence judgment, or disposition into the a06 template.

Run `python verify-prior-review-crosswalk.py` from this directory to verify the old response digest, both candidate identities, all 348 row mappings, packet-owned field comparison, current blank reviewer fields, and the crosswalk checksums.
