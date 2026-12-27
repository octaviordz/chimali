# Historical T189 and T207 manifest inputs

The two historical packet manifests cover files stored in more than one location.
For a full verification, assemble copies in a temporary directory and compare
each file against the original SHA-256 entry. Leave the archived inputs unchanged.

## T189 coverage accounting

Use the local files under `t189-coverage-accounting-followup-20261213/` and the
following members of [the R5 archive](t189-remediation-review-handoff-r5-f5c86b1-20261214.zip). The candidate is
`f5c86b1d`. These reports predate the corrected captures. The response remains
supplemental and grants no independent approval.

| Relative manifest path | R5 archive member |
| --- | --- |
| `accepted-target/core_common.xml` | `coverage-refresh/accepted-target/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/reports/modules/core_common.xml` |
| `accepted-target/counters.json` | `coverage-refresh/accepted-target/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/counters.json` |
| `accepted-target/inventory.json` | `coverage-refresh/accepted-target/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/inventory.json` |
| `accepted-target/manifest.json` | `coverage-refresh/accepted-target/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/manifest.json` |
| `accepted-target/repository.xml` | `coverage-refresh/accepted-target/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/reports/repository.xml` |
| `candidate/core_common.xml` | `coverage-refresh/candidate-run/reports/modules/core_common.xml` |
| `candidate/counters.json` | `coverage-refresh/candidate-run/counters.json` |
| `candidate/inventory.json` | `coverage-refresh/candidate-run/inventory.json` |
| `candidate/manifest.json` | `coverage-refresh/candidate-run/manifest.json` |
| `candidate/repository.xml` | `coverage-refresh/candidate-run/reports/repository.xml` |

The local coverage-accounting transfer ZIP has SHA-256 `9231870ea18ea53bfd975e8795017c9376ceb64ac2c202c7dab343afd128d8d1`. All 17 members match the committed packet files or the archived R5 members byte for byte.

## T207 focused reassessment request

For `t207-t188-defect-reassessment-request-20261215/SHA256SUMS.txt`, use the
two local Markdown files and retrieve the unchanged review archive from
commit `79d9b06517f7c75d1b1d540ed6b473df2aadef7e` on the provenance branch.
The archive path in that commit is
`specs/065-security-secret-cleanup/evidence/t189-t213-review-response-20261215.zip`.
Use a binary-safe Git export. The request itself records no new disposition.
