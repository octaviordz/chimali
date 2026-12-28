# T172 vault ownership worktree evidence — 2026-12-12

Base candidate: `8183b9d82ccbdf10c6b9038c3122b7ab11a9538c` / tree `67efb19350ce8e2a4756e737172fd591515b3507`. The worktree is dirty and includes T170/T171 implementation and evidence changes. The exact T172 source paths in `heap-evidence-manifest.json` match the base candidate, and the tested heapAudit APKs are separately hash-bound; this is implementation evidence, not a clean canonical candidate capture or independent disposition.

## T172 row scope

`vault-row-map.csv` assigns each of the ten IDs from `t168-unresolved-source-index-8183b9d-20261212.csv` once. It records the source hash, concrete owner assertion, tested evidence scope, limitations and next action. The map is an implementation assessment only. It does not alter the `Unresolved` owner dispositions in `t168-owner-reconciliation.csv`.

## Host and device validation

- `:feature:vault:testDebugUnitTest --rerun-tasks`: 119 tests across 23 reports, zero failures/errors/skips.
- `SensitiveDetailScreenDisposalTest`: 6/6 on each of Mi A2/API 29, Nokia 5.4/API 33 and Android Test ATD/API 35 (18 total).
- `LabelManagerLifecycleCleanupTest`: 1/1 on each of those three devices (3 total).
- `VaultOwnershipNavigationTest`: 21/21 on each of those three devices (63 total). Includes backgrounding, failed save and retry, cancellation/late completion, system-back and graph disposal cases.
- Fresh synthetic heap cohorts in the restricted local directory captured 16 HPROFs across detail disposal and ViewModel item deletion on Mi A2/API 29 and Android Test ATD/API 35. Each run passed 1/1, with no capture cleanup errors. The positive control was strongly rooted at every checkpoint. Target markers were strongly rooted while active and had zero strong-root hits at disposed/deleted and terminal checkpoints. The inspector still found unrooted target matches (six per target marker after detail disposal; 10/7/7 in deletion checkpoints; and three unrooted baseline hits in each deletion baseline). Their origin is unknown and no erasure claim is made.

Sanitized checkpoint counts are in `heap-marker-results.csv`. Full marker dictionaries, raw HPROFs and path-bearing analyzer reports remain only in the restricted directory recorded in the manifest. The verifier rechecks candidate/source/APK identity, all 16 capture hashes and analyses, positive controls, active roots, terminal reachability, and sanitized totals:

```powershell
python -B specs/065-security-secret-cleanup/evidence/t172-vault-ownership-worktree-20261212/verify.py --collect --raw-dir D:\temp\SEC065-heap-t172-8183b9d-20261212
python -B specs/065-security-secret-cleanup/evidence/t172-vault-ownership-worktree-20261212/verify.py --verify --raw-dir D:\temp\SEC065-heap-t172-8183b9d-20261212
```

## Limits and owner status

These are synthetic `heapAudit` runs on one physical API 29 phone and one API 35 emulator. Java GC-root reachability does not establish byte-level zeroization, native/provider/OS/rendering/IME removal, clipboard history, storage/WAL/media erasure, process-death behavior, production R8/signing, iOS behavior or OEM-wide behavior. The ViewModel deletion cohort is separate from UI deletion orchestration; the detail cohort is not a full user-facing vault ceremony. The `EntrySaveError` boundary still accepts a `String`; current ViewModel call sites use fixed messages, but the component does not enforce that contract for future callers. Keep all ten reviewer dispositions Unresolved until the candidate-bound independent review addresses the row-specific claims. T172 implementation mapping and scoped checks are complete; T168 remains open.
