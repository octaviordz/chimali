# T177 c90 owner reconciliation

This package is a separate, reproducible reconciliation for candidate `c90dcff66996510ae0f74a2b2fbf94654fe0fc55` (tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`). It treats the sealed 8183b9d register as read-only input and writes only c90-suffixed outputs. It does not create or carry forward independent reviewer decisions.

## Reproduce

From the repository root, run:

```powershell
python specs/065-security-secret-cleanup/evidence/t169-reconcile.py
python specs/065-security-secret-cleanup/evidence/t169-reconcile.py --verify
python -m unittest specs/065-security-secret-cleanup/evidence/test_t169_reconcile.py -v
```

The reconciler reads Git blobs from the exact 8183b9d and c90 commits. The c90 `source-inventory.json` bytes match the preserved copy and identify the historical canonical inventory at e4c64e9 / tree a8acf6c. Its mappings are retained as historical data and are not represented as a newly refreshed canonical inventory.

## Outputs

- `t168-owner-reconciliation-c90dcff6.csv`: all 348 unique owner IDs, exact c90 source digest, prior 8183b9d digest and disposition, historical canonical path/mapping, and decision requirement.
- `t168-inventory-reconciliation-c90dcff6.csv`: six prior removals and 25 prior additions kept as a separate inventory scope, with c90 Git digest and canonical inventory mappings.
- `t169-c90-changed-source-assessment.csv`: all nine files in the 8183b9d-to-c90 app/core/feature diff, including the new `HdkTypesOwnershipTest.kt` source and mapped owner IDs.
- `t169-c90-historical-mapping-discrepancies.csv`: the four known owner-to-canonical path discrepancies, with no equivalence inferred.
- `t169-c90-owner-decision-worklist.csv`: every owner requiring a row-specific decision because its prior state is unresolved/pending, its source changed or is missing/reintroduced, or its historical mapping differs.
- `t169-c90-reconciliation-summary.json` and `SHA256SUMS.txt`: deterministic totals and output hashes.

## Result

The reconciliation reports 348 owners: 338 unchanged and 10 changed or still removed (six changed owner-source rows and four paths still removed). It finds nine changed Git paths, four historical mapping discrepancies, six removals, 25 additions, and 105 owners requiring decisions. The effective reconciliation states are 245 `Accepted with limitations`, 92 `Unresolved`, and 11 `Pending source reassessment`. Those are carry-forward/reassessment states, not fresh review dispositions or release approval. No automatic upgrades are allowed; changed and still-removed source rows remain pending.

The 8183b9d inputs are covered by `baseline-8183b9d/SHA256SUMS.txt`; c90 output hashes are in this directory's `SHA256SUMS.txt`. Existing baseline evidence is unchanged.
