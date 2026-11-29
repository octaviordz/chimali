# T121 current candidate classification, boundary and owner-outcome reconciliation

- Date: 2026-11-25.
- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Current candidate-scoped source-inventory record: SHA-256 `C964C72F1C2DAA3F839DDD1D1B69C9C65EEEA2EC29F8A359A65BFC9B3755FC58`; 14 modules, 736 file records, 640 usage records.
- This refresh supersedes the 2026-11-24 crosswalk source-inventory digest and its search-cue counts. The retained verifier checks against a separate clean candidate worktree and canonical register IDs.

## Candidate source and usage reconciliation

- The inventory declares the frozen commit/tree. All 14 inventory modules match `settings.gradle.kts`; no duplicate source paths were found.
- All 736 inventory paths exist in the frozen candidate checkout and all recorded source SHA-256 values match (0 missing paths, 0 mismatches).
- All 640 usage rows link to listed source files in both directions (0 broken links); all rows have an application owner and at least one classification; there are 0 references to unknown canonical classification or boundary IDs.
- Canonical registers contain 23 classifications and 18 boundaries. 22 classifications and 17 boundaries have active usages. `CLS-VAULT-004` and `BND-UI-004` remain intentionally unused/dormant; no active usage has an invalid reference.

## Classification row counts

| Canonical classification | Active usage rows | Open/unverified status cues | Evidence IDs with test/assertion cues |
|---|---:|---:|---:|
| CLS-ERR-001 | 98 | 81 | 72 |
| CLS-FIDO-001 | 189 | 174 | 133 |
| CLS-FIDO-002 | 205 | 185 | 138 |
| CLS-FIDO-003 | 4 | 4 | 2 |
| CLS-FIDO-004 | 62 | 56 | 32 |
| CLS-FIDO-005 | 15 | 15 | 15 |
| CLS-FIDO-006 | 27 | 19 | 6 |
| CLS-FIDO-007 | 11 | 11 | 9 |
| CLS-FIDO-008 | 38 | 33 | 33 |
| CLS-FIDO-009 | 17 | 15 | 5 |
| CLS-FIDO-010 | 2 | 2 | 1 |
| CLS-KEY-001 | 48 | 40 | 19 |
| CLS-KEY-002 | 19 | 17 | 11 |
| CLS-KEY-003 | 52 | 50 | 34 |
| CLS-KEY-004 | 19 | 18 | 11 |
| CLS-KEY-005 | 11 | 10 | 7 |
| CLS-KEY-006 | 5 | 3 | 4 |
| CLS-PLATFORM-001 | 7 | 3 | 3 |
| CLS-PLATFORM-002 | 7 | 6 | 3 |
| CLS-VAULT-001 | 125 | 112 | 65 |
| CLS-VAULT-002 | 31 | 26 | 21 |
| CLS-VAULT-003 | 64 | 55 | 42 |
| CLS-VAULT-004 | 0 | 0 | 0 |

## Boundary row counts

| Canonical boundary | Active usage rows | Open/unverified status cues | Evidence IDs with test/assertion cues |
|---|---:|---:|---:|
| BND-ERR-001 | 42 | 35 | 31 |
| BND-SYS-001 | 1 | 1 | 1 |
| BND-SYS-002 | 1 | 1 | 1 |
| BND-SYS-003 | 2 | 2 | 2 |
| BND-UI-001 | 21 | 17 | 7 |
| BND-UI-002 | 18 | 16 | 1 |
| BND-UI-003 | 4 | 4 | 1 |
| BND-UI-004 | 0 | 0 | 0 |
| BND-UI-005 | 13 | 9 | 3 |
| BND-UI-006 | 4 | 3 | 1 |
| BND-UI-007 | 4 | 4 | 1 |
| BND-UI-008 | 9 | 8 | 3 |
| BND-UI-009 | 11 | 11 | 5 |
| BND-UI-010 | 4 | 1 | 1 |
| BND-UI-011 | 4 | 4 | 2 |
| BND-UI-012 | 3 | 3 | 2 |
| BND-UI-013 | 1 | 1 | 0 |
| BND-UI-014 | 3 | 3 | 2 |

Open/unverified and test/assertion columns are lexical triage cues only. They do not prove assertion independence, candidate applicability, terminal-event coverage, or sufficiency.

## Candidate-specific owner/outcome gap status

- 296 usage rows now carry the frozen candidate revision; 344 still rely on a prior/historical revision and remain in the owner/outcome gap register.
- The earlier gap register had 348 rows; 344 still carry historical revisions, and 0 current historical rows are missing from that register.
- Four prior gap rows now carry candidate-3b revision metadata: U-APP-SESSION-TRIM-001, U-FIDO-MNEMONIC-DEVTOOLS-UI-001, U-FIDO-MNEMONIC-QR-SCANNER-001, U-VAULT-LIST-STATE-OWNER-001. This is a revision-scope update, not evidence that all applicable terminal outcomes have independent assertions.
- T121 remains partial: this audit establishes path/hash/module and canonical-ID reconciliation, not the adequacy of candidate assertions. Each of the 640 owner rows still requires its applicable success, failure, cancellation/interruption, partial/never-started, disposal/session and persistence/diagnostic terminal outcomes to be mapped to independent assertions or explicitly justified as inapplicable. Provider/native/platform copies and heap retention remain open unless separately evidenced.

## Reproduction

Run `verify-t121-inventory.ps1` in this bundle with `-RepositoryRoot` set to this checkout and `-CandidateRoot` set to a clean worktree at candidate 3b. The verifier and captured result are retained beside this report.

