# T182 — inventory/canonical reconciliation for c90dcff6 (2026-12-13)

Reconciles the T177/T180 candidate source **additions (25)**, **removals
(6)**, and the **four historical mapping discrepancies** against
`specs/065-security-secret-cleanup/source-inventory.json` (canonical
inventory commit `e4c64e947bc9d06740c30068d764570d536a2a39`, tree
`a8acf6c59230d2a6e69de89d35aaba65d08acabc`) and the received T180
independent review.

## Method

For each of the 35 records (31 inventory + 4 mapping discrepancies):

1. Recomputed the candidate SHA-256 via `git show
   c90dcff66996510ae0f74a2b2fbf94654fe0fc55:<path>` and compared it to the
   T169 reconciliation fingerprint — **0 mismatches** (the 6 removals are
   absent at c90, recorded `n/a`).
2. Looked up the path in `source-inventory.json` to retain the canonical
   fingerprint (`canonical_sha256`) and `canonical_usage_ids` — historical
   fingerprints preserved for all 6 removals.
3. Bound the independent reviewer disposition from
   `../t180-independent-review-response-c90dcff6-20261213/review-response-completed.csv`
   via `review_item_id` (`INV-ADDITION-<path>`, `INV-REMOVAL-<usage_id>`,
   `USAGE-<id>`).

## Results (`t182-reconciliation.csv`, 35 rows)

| Group | Records | Reviewer disposition |
|---|---|---|
| Inventory additions | 25 | 25 Accepted with limitations |
| Inventory removals (6 Passkey paths) | 6 | 6 Accepted with limitations |
| Mapping discrepancies | 4 | 2 Accepted with limitations (`U-APP-DIAGNOSTIC-VAULT-R8-001`, `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`); 2 Unresolved (`U-CLIP-OBSERVER-TEST-MANIFEST-001` — different path `androidTestClipboardAudit` vs canonical `clipboardAuditAndroidTest`; `U-FIDO-HMAC-PROCESSOR-OWNER-001` — `CredentialBoundHmacDeriver.kt` vs canonical `HmacSecretProcessor.kt`) |

## Substantiation status

- All 25 additions: candidate presence hash-verified; canonical inventory
  absent (new files) — consistent with `canonical_file_present=false`.
- All 6 removals: candidate absence confirmed at c90; canonical inventory
  present with retained SHA-256 fingerprints and usage IDs — consistent
  with reviewed removal.
- Mapping discrepancies: candidate paths exist; canonical mapping status
  (`unmapped` / `different path`) recorded without inferring equivalence.
  The two reviewer-Unresolved rows remain **explicitly open** — no
  equivalence was asserted and none is claimed here.
- No disposition was upgraded by this artifact; reviewer dispositions are
  recorded verbatim. Unsupported records stay open per FR-001/002/016.

## Revalidation flag — Phase 33 (2026-12-13)

The dispositions summarized above derive from the T180 review split that Phase 33
superseded (keyword-rule review; the 53/83 tally cannot establish assurance).
The c90 hash bindings, canonical fingerprints, and git presence/absence facts in
`t182-reconciliation.csv` remain valid evidence, but the per-row dispositions
attached to them **must be revalidated** by the independent reviewer (T188 scope)
before they are relied on. This flag does not change any recorded value.
