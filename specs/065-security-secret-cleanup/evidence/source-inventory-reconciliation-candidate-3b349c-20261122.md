# Candidate source-inventory reconciliation — 2026-11-22

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Inventory: `specs/065-security-secret-cleanup/source-inventory.json`.

## Structural reconciliation

The inventory was rebound to the frozen candidate after comparing its 736 file records with the Windows checkout. Eight stale file hashes were refreshed for the clipboard observer, clipboard services and tests, Vault caller and test, and observation runner. A later byte-exact comparison against the clean detached candidate checkout found 271 digest differences caused solely by the main checkout's CRLF versus candidate checkout's LF line endings: after byte-wise CRLF-to-LF normalization, all 271 file contents matched exactly. The inventory SHA-256 fields are now set to the raw bytes in the clean candidate checkout. A repeat raw-byte check found all 736 paths present and all 736 SHA-256 values matching the frozen checkout.

The inventory contains 640 unique usage IDs. File-to-usage and usage-to-file links reconcile in both directions, and every file marked Relevant has a usage. Its 14 configured module paths match the 14 Gradle includes in `settings.gradle.kts`.

All 22 classification IDs used by inventory rows resolve to the canonical register. The register contains one additional row, `CLS-VAULT-004` (Exact-Match Search Tokens), with no usage; the existing register note documents that no active token producer was found and retains the row pending an explicit register decision. All 18 referenced platform-boundary IDs resolve, and all 18 canonical boundary rows are referenced.

## Limits

This is structural and source-hash reconciliation. It does not establish that all 640 usage assessments are semantically complete, that every application-owned value has an independent assertion for each applicable terminal outcome, or that remaining retention gaps are resolved. In particular, the six changed clipboard owner/test paths received fresh hashes, but their full owner-to-outcome assertion mapping is still open. No runtime, diagnostic-destination, heap-erasure or release-acceptance claim follows from these counts. T121 remains open.
