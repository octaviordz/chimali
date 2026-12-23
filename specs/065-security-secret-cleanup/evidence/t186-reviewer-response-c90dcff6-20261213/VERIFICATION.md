# T186 response verification - 2026-10-13

Source archive: D:/temp/T186-c90-review-transfer.zip
Archive SHA-256: 1ec5720d34b2759b31bc9aef8134b48409e2e969d6dcb7a4e9c2b9219207aa6f (matches reviewer-stated hash)

## Manifest verification
- R2-SHA256SUMS.txt: R2.csv OK (sha256 c12bf8e89b3567498755752ecff237ac8f83754d1c636d3119c1a35d0ac71e69)
- R3-SHA256SUMS.txt: R3.csv OK (sha256 5798d00a72e42fb398355837cf4bd912dbb53d3e04bb2c99a3669666d08dd777)

## ID-set verification
- R2 rows: 20 (expected 20); R3 rows: 16 (expected 16); total 36
- Distinct IDs: 36/36; duplicates: none
- R2/R3 overlap: none
- All 36 IDs present in frozen t181-tracking.csv: True
- All 36 rows had review_status=open_pending_reassessment in snapshot: True
- Packet-owned fields (cols 1-17) unchanged vs tracking snapshot: PASS
- Six reviewer fields populated on all rows: PASS
- Dispositions: R2 {'Accepted with limitations': 12, 'Unresolved': 8}; R3 {'Unresolved': 4, 'Accepted with limitations': 12}

## Recomputed tracking counts (t181-tracking-r2.csv, 83 rows)

Decision per row = reviewer_disposition where present, else snapshot disposition.

- Accepted with limitations: **28** (4 prior removal rows + 24 new: R2 12 + R3 12)
- Unresolved: **55** = 12 new reviewer-unresolved (R2 8 + R3 4) + 39 precondition-unmet + 4 external gates
- Matches READ-ME expectation exactly. No discrepancy.

Note: `USAGE-U-FIDO-HMAC-PROCESSOR-OWNER-001` (external gate) carries a stale `effective_disposition=Accepted with limitations` marker alongside `disposition=Unresolved` and flag `historical_mapping_discrepancy`; counted as unresolved per its disposition field. Flagged for T188.
