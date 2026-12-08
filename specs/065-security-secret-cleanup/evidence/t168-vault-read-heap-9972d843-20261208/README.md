# T168 vault read/delete heap supplement — candidate 9972d843

This supplement records an exact-candidate synthetic heap observation of the vault list-read and successful delete path for candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6` / tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.

## Test and result

`LeakCanaryMnemonicOwnerTest.vaultViewModelDeleteClearsSyntheticListedItemOwners` passed once on the physical Xiaomi Mi A2 / Android 10 / API 29 and once on the Android 15 / API 35 ATD emulator. Each run captured baseline, active-list, deleted, and terminal checkpoints. The test saves a synthetic item through the production `VaultService` binding, loads it through `VaultViewModel`, verifies the list-owned title/payload/CRDT arrays are cleared after deletion, confirms the database projection is absent and aggregate is deleted, then drops references before the terminal checkpoint.

At the active checkpoint, all three target marker kinds had 25 matches and 3 strongly rooted matches on each device. Deleted and terminal checkpoints each had 24 target matches and 0 strongly rooted matches on both devices. Two positive-control objects remained strongly rooted in every checkpoint. The remaining unrooted target matches have unknown origin.

This cohort is relevant to both `U-VAULT-REPOSITORY-READ-OWNER-001` and `U-VAULT-ITEM-MUTABLE-OWNER-001`: the active list state is read through `VaultViewModel.LoadItems` → `VaultService.getItems` → the production `VaultRepositoryImpl` binding, and deletion runs back through that service. It covers only the successful synthetic path and sampled managed-heap strong-root reachability. It does not cover direct repository error/cancellation behavior or establish zeroization, Android SQLite/native/provider copies, WAL or physical-media erasure, production R8/signing, or real-secret behavior.

## Protected artifacts and verification

Raw HPROFs, marker dictionaries, detailed analyzer output, compiled analyzer classes, capture summaries and instrumentation transcripts remain outside Git in the restricted directory recorded by `heap-evidence-manifest.json`. The packet contains only artifact names/digests and sanitized counts. The audit APKs were absent before installation and were uninstalled after both runs; read-back confirms both packages absent on each device.

Run `python verify-vault-heap.py` from this directory. The verifier binds the candidate commit/tree and exact source blobs, checks both passing capture summaries, re-hashes all restricted artifacts and APKs, validates the sanitized marker counts, and checks the recorded ACL and package-cleanup receipts. This supplement requests independent reassessment for candidate `9972d843`; it does not modify the earlier d441834 reviewer response or close T168.
