# T189 historical coverage report recovery

The candidate report inputs are preserved here with their original manifest hashes. The accepted-target entries are byte-identical to files at commit `e652a2d8bdf267565913de7bef0688bea3b7967e`. Recover them from the paths below and check their SHA-256 against the local packet manifest.

| Target packet entry | Repository path at the recorded commit |
| --- | --- |
| `accepted-target/core_common.xml` | `specs/065-security-secret-cleanup/evidence/t162-retained-candidate-54e341fc-20261201/published-baseline/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/reports/modules/core_common.xml` |
| `accepted-target/counters.json` | `specs/065-security-secret-cleanup/evidence/t162-retained-candidate-54e341fc-20261201/published-baseline/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/counters.json` |
| `accepted-target/inventory.json` | `specs/065-security-secret-cleanup/evidence/t162-retained-candidate-54e341fc-20261201/published-baseline/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/inventory.json` |
| `accepted-target/manifest.json` | `specs/065-security-secret-cleanup/evidence/t162-retained-candidate-54e341fc-20261201/published-baseline/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/manifest.json` |
| `accepted-target/repository.xml` | `specs/065-security-secret-cleanup/evidence/t162-retained-candidate-54e341fc-20261201/published-baseline/runs/5826020c-430c-4dc2-82cd-3bee8014a5ae/reports/repository.xml` |

The two class counters in the retained XML reproduce the 66-instruction candidate difference and the 82-instruction transformed-target difference. This check preserves the historical discrepancy. It does not establish class-byte equivalence or alter the later corrected coverage decision.
