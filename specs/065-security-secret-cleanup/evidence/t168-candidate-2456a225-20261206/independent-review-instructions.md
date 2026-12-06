# Independent Review Instructions — Candidate `2456a225`

Review candidate `2456a2254ef597ccd63e5e34af9626a04c869720` (tree `a546944d4dbb5a92c428271ab05e4ab98bbc108f`) using this packet and the exact source commit. Verify the packet hashes and source inventory before assessing evidence.

Complete all five reviewer-owned columns for each of the 348 rows in `t168-independent-review-response-template.csv`. The original candidate’s dispositions and the `01b1d8a` addendum do not carry forward. For each row, state whether the assertion is supported, whether the exact-candidate test/runtime evidence applies, whether heap evidence is applicable and present, and give a scoped disposition and rationale. Keep rows unresolved where the available evidence does not establish the claim.

Review the newly mapped evidence especially carefully:

- `U-CONSENT-SQL-001`, `U-RP-SCHEMA-001`, `U-FIDO-RP-STATISTICS-QUERY-REMOVAL-001`, and `U-PASSKEY-SCHEMA-001`: inspect `SensitiveSqlDelightQueriesTest.kt` and its exact-candidate XML. It exercises generated SQLDelight queries and SQLite rows; decide what this does and does not establish about generated mapper copies, driver/native buffers, storage, and cleanup.
- `U-FIDO-CREDENTIAL-REPOSITORY-API-OWNER-001`: inspect the exact candidate’s interface-typed `CredentialRepositoryImplTest` and its XML. Decide which public API ownership paths are actually exercised.
- `U-CORE-BUILDVARIANT-IOS-001`: this API 35 Android capture does not provide iOS build or runtime evidence.

Reassess prior concern areas against this exact candidate, including clipboard assertions and process termination, exceptional cleanup, Bluetooth exception handling and removed-module treatment, test-report attribution, inventory rationale, HMAC/signing behavior, vault deletion, and stale-detail dismissal. Candidate-specific synthetic heap evidence is in `heap-api29-api35-20261206/` and clipboard lifecycle evidence is in `clipboard-api29-api35-20261206/`. Verify each nested `SHA256SUMS.txt` and manifest. Raw HPROFs, marker dictionaries, and controller working files remain outside Git in the restricted paths named in the manifests; committed heap reports and clipboard JSONs are sanitized. Review every API 29/API 35 observation and preserve the limits: process termination is `Observed`, force-stop is `Unverified`, the first API 35 replacement attempt is `Unverified`, and heap matches that are unrooted have unknown origin. Older `01b1d8a` results and dispositions do not apply to this candidate.

Record an overall disposition as **Pending** unless all required evidence and independent-review requirements are satisfied. This coverage comparison is comparison-only, not integration or release approval. Return the completed CSV, independent disposition, findings, and a checksum manifest in a separate sibling response directory named `t168-independent-review-response-2456a225-YYYYMMDD/`. Do not edit this packet or its blank template.
