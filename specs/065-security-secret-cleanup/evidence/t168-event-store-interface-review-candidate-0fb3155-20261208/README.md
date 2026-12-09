# T168 EventStoreRepository Interface Review

## Candidate binding

- Candidate commit: `0fb3155353714dd838f12077950ebd2260fccf0a`
- Candidate tree: `32c3283a14db1d64cf107a071b18242c4e00e817`
- Review row: `U-CORE-DOMAIN-EVENT-STORE-CONTRACT-001`
- Scope: narrow ownership-contract evidence for the active Vault and Passkey implementations of `EventStoreRepository`.

The exact candidate checkout ran the focused Vault JVM host suite (9/9) and Passkey Android Host suite (24/24). Both suites use synthetic values and an in-memory SQLite driver. The reviewer should assess whether the two named interface-level cases adequately establish that append borrows caller-owned mutable buffers and successful reads transfer independent owners that can be cleared independently.

This packet does not claim device runtime, heap, native/provider/WAL/media erasure, production R8/signing, hosted integration, release readiness, or completion of T168. It is not a canonical coverage capture. The `9972d843` response remains unchanged and candidate-bound; this packet requests a separate reassessment for the named row only.

## Contents

- `candidate-binding.json`: exact candidate/tree, five source blobs, and two focused reports with expected suite/test case identities.
- `sources/`: exact candidate interface, both implementations and both focused test files.
- `reports/`: JUnit XML from the clean candidate checkout.
- `review-response-template.csv`: one-row reassessment request. Reviewer-owned columns are blank.
- `independent-review-instructions.md`: disposition scope and limits.
- `verify.py`: local integrity and binding checks.
- `SHA256SUMS.txt`: hashes for packet files, excluding this checksum file.

## Verification

From this directory, run `python -B verify.py`. A successful result confirms file hashes, candidate source blob identity, report suite/case counts, and blank reviewer disposition fields. It does not constitute independent approval.
