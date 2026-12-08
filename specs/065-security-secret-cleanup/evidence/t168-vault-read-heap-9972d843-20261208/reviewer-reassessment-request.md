# Reviewer reassessment request — vault read/delete heap cohort

Candidate: `9972d843a02d1f924519e8c8f5875feb67ea22d6` / tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.

Please review `README.md` and `heap-evidence-manifest.json`, then reassess the exact-candidate scope of:

- `U-VAULT-REPOSITORY-READ-OWNER-001`: the active list item is returned by `VaultViewModel.LoadItems` → `VaultService.getItems` → the production `VaultRepositoryImpl` binding before the deletion phase.
- `U-VAULT-ITEM-MUTABLE-OWNER-001`: the same successful synthetic deletion path invokes `VaultService.deleteItem`, clears the retained list-owned mutable fields, removes the database projection and tombstones the aggregate.

The two device runs each passed 1/1. Each active checkpoint had 3 strongly rooted target matches; deleted and terminal checkpoints had 0 strongly rooted target matches, while 24 unrooted target matches remained. The two positive-control objects remained rooted. Please state whether each row merits a narrow “Accepted with limitations” disposition or remains unresolved, and correct any rationale that describes this cohort as absent. Keep failure/cancellation paths, unknown-origin unrooted matches, Android SQLite/native/provider/WAL/media erasure, production R8/signing, and real-secret behavior open. Do not transfer this supplement to d441834 or modify its reviewer-owned response; this request is for candidate `9972d843`.

Overall T168 remains Pending and open.
