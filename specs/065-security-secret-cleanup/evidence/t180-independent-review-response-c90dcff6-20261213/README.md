# T180 independent review response — candidate c90dcff6 (2026-12-13)

Completed reviewer response to the T180 consolidated review packet
(`evidence/t180-consolidated-review-c90dcff6-20261213/`), received via the
reviewer and preserved verbatim here, separate from the request packet.

## Files

- `review-response-completed.csv` — all 136 `review_item_id`s in template
  order; only the six `reviewer_*` columns filled; all 28 column headers and
  all 22 packet-owned fields byte-identical to the template (0 mismatches).
  Note: the file carries a UTF-8 BOM on the header row; data rows and IDs are
  unaffected.
- `review-disposition-summary.json` — reviewer disposition summary.
- `review-response-SHA256SUMS.txt` — reviewer manifest; both hashes verified
  locally (`c9a6e724…fdc62` CSV, `f6a87e4c…e1ad4` JSON — both pass).

## Third-party verification performed (2026-12-13)

- Manifest hashes: 2/2 pass.
- Row count: 136 = template 136; ID set and order identical; no duplicates.
- Column order identical; the only header difference is the response CSV's
  UTF-8 BOM (`\ufeff` prefix on `review_item_id`).
- Immutable packet-owned columns: 0 mismatches across all 136 rows.
- Reviewer cells: 816/816 populated (6 columns × 136 rows).
- `record_type` split: 105 usage-owner rows (blank record_type) + 25
  inventory additions + 6 inventory removals = 136.

## Published disposition counts

| Category | Count |
|---|---|
| Accepted with limitations | 53 |
| Unresolved (missing/insufficient evidence, not confirmed defects) | 83 |
| Confirmed defects | 0 |
| External release gates (not granted) | release/signing/R8 acceptance; hosted integration/publication; production device/provider/OS/IME applicability; physical BLE/HID interoperability; iOS execution; candidate-wide heap coverage |

Counts verified against the response CSV itself, not only the summary JSON
(`Counter(reviewer_disposition)` = {Unresolved: 83, Accepted with
limitations: 53}).

## Scope notes

- Dispositions are conservative: Unresolved rows represent missing or
  insufficient evidence for row-specific claims, not demonstrated defects.
- Accepted rows are limited to their mapped claims (assertion adequacy,
  runtime/heap applicability, and limitations are recorded per row).
- The capture remains `TransformedTargetComparisonOnly`, promotion-ineligible;
  this review does not establish release, signing, R8, hosted-integration,
  or production acceptance. External release gates remain open.
