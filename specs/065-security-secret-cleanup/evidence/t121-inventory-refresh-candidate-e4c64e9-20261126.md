# T121 candidate inventory refresh — `e4c64e9` — 2026-11-26

## Candidate identity and inputs

- Candidate commit: `e4c64e947bc9d06740c30068d764570d536a2a39`
- Candidate tree: `a8acf6c59230d2a6e69de89d35aaba65d08acabc`
- Candidate checkout: `D:\temp\chimali-sec065-5148c8`; clean at verification.
- Previous inventory commit: `b41c83873dc8d0757b7c63cdc245e6c86aa46e50` / tree `ee52684caf24655f8609de90aecf211e3bad02a4`.
- Refresh script: `evidence/candidate-e4c64e9-t121-inventory-refresh-20261126/refresh-t121-inventory.ps1`.

The refresh updates the candidate/tree identity, module list, and source hashes from the exact e4c64e9 checkout. It drops three removed `:core:bluetooth` project records that had no classified usage rows and updates the hashes for `app/build.gradle.kts` and `settings.gradle.kts`. It retains all usage provenance and prior assessments. The candidate code changes add no new classified usage rows.

## Structural verification

The two retained verifiers were run against the clean e4c64e9 checkout:

```text
pwsh -NoProfile -File evidence/candidate-e4c64e9-t121-inventory-refresh-20261126/verify-inventory.ps1 `
  -RepositoryRoot D:\octav\source\repos\Chimali `
  -CandidateRoot D:\temp\chimali-sec065-5148c8 `
  -CandidateRevision e4c64e947bc9d06740c30068d764570d536a2a39 `
  -CandidateTree a8acf6c59230d2a6e69de89d35aaba65d08acabc

pwsh -NoProfile -File evidence/candidate-e4c64e9-t121-inventory-refresh-20261126/verify-worklist.ps1 `
  -RepositoryRoot D:\octav\source\repos\Chimali `
  -CandidateRoot D:\temp\chimali-sec065-5148c8
```

Both completed successfully:

- Configured modules: 13 in settings and inventory; no differences.
- Inventory: 730 unique file records; all candidate source hashes match; no missing files, broken bidirectional links, missing owners/classifications, or invalid classification/boundary references.
- Usage/worklist: 637 unique rows; no missing, extra, duplicate, or metadata-mismatched rows; reviewer fields remain blank.
- Boundary applicability subset: 497 expected blank-boundary rows; all match the full worklist; no reviewer fields populated.
- Candidate usages: 0 new candidate-revision usage records; 637 retained historical-provenance rows whose current source hashes are verified against e4c64e9.
- Prior outcome-gap register: 348 rows remain historical; 289 current historical usages are not represented in that register and require review against their recorded assessments/evidence.
- Dormant unused classifications/boundaries still requiring documented disposition: `CLS-VAULT-004` and `BND-UI-004`.

This verifies inventory structure and source identity only. It does not verify semantic ownership, terminal-outcome assertions, boundary applicability, or the absence of unresolved retention findings.

## Artifact hashes

| Artifact | SHA-256 |
| --- | --- |
| `source-inventory.json` | `435481669f795bca0e132b122042b9721c943192b3a013ffc386642d01c43d82` |
| `t121-independent-review-worklist-candidate-e4c64e9-20261126.csv` | `8f55474b4b1f09f68dd976c69ddb801cca5fa3a33617019a73b6264d3f569658` |
| `t121-boundary-applicability-review-candidate-e4c64e9-20261126.csv` | `8d92a247d036437506d253ce34b1a52a90c87c2b5468655737f46bfdce08ae81` |

Verification output and scripts are retained under `evidence/candidate-e4c64e9-t121-inventory-refresh-20261126/`.

## T121 disposition

T121 remains **open**. Independent semantic review of all 637 usages, boundary applicability for the 497-row subset, and per-owner terminal-outcome assertion reconciliation are pending. The candidate worklist is ready at `evidence/t121-independent-review-worklist-candidate-e4c64e9-20261126.csv`; the handoff is `evidence/t121-independent-review-handoff-candidate-e4c64e9-20261126.md`.
