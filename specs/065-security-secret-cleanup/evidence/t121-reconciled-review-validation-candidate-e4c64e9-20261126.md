# T121 reconciled review validation — candidate `e4c64e9`

Date: 2026-11-26  
Candidate: `e4c64e947bc9d06740c30068d764570d536a2a39` / tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`

The earlier inventory/worklist verifier intentionally requires reviewer fields to be blank. It is not suitable for the completed reviewer matrices. The separate verifier `evidence/candidate-e4c64e9-t121-inventory-refresh-20261126/verify-reconciled-review.ps1` checks the reviewed matrices while preserving their reviewer entries.

## Invocation and result

```powershell
pwsh -NoProfile -File 'specs/065-security-secret-cleanup/evidence/candidate-e4c64e9-t121-inventory-refresh-20261126/verify-reconciled-review.ps1' `
  -RepositoryRoot 'D:\octav\source\repos\Chimali'
```

```text
Candidate=e4c64e947bc9d06740c30068d764570d536a2a39 / a8acf6c59230d2a6e69de89d35aaba65d08acabc
Reviewed rows=637; unique=637; source/hash/metadata/reviewer errors=0
Blank-boundary rows=497; subset rows=497; copied-row mismatches=0
Accept with limitation=637; BND-ERR-001 Not applicable=24
Worklist SHA-256=CCB66881EDB0DC7ED7CF4DEEC5481968B838B99BBA525C2A42BFC69A6077CCA3
Subset SHA-256=768028E416A48979D38C2B59C1D323DB884298EFFE5EFE7ACC625DBD7F32A520
Reviewer response SHA-256=41F6F48E704FE8AFAD26D5D9B6CFE731B0CDFBB33EC4E1A7B7426D014A47D8B2
```

The check confirms candidate identity, unique worklist coverage, source/hash and canonical metadata consistency, populated reviewer fields, exact subset copying, and the corrected 24-row BND-ERR-001 disposition. It validates artifact structure; it does not independently re-evaluate the reviewer’s judgments or prove missing runtime outcomes.

The repository evidence-index validator was also run with `-CandidateRevision e4c64e947bc9d06740c30068d764570d536a2a39` after correcting two T123 index rows. It reported `Records=1054 Errors=0 ArtifactHashes=4058 SyntheticRejections=20`. This confirms the current evidence index is structurally valid for this candidate; it is not a T121 semantic or runtime acceptance result.

## Remaining T121 gaps

T121 remains open. The reviewer’s reconciled outcome register still identifies 348 historical usages without candidate-e4 outcome re-execution. Provider/native heap behavior, platform/OEM retention, and production-signed release behavior also remain unverified. These limits are recorded in the independent review response and follow-up reconciliation.
