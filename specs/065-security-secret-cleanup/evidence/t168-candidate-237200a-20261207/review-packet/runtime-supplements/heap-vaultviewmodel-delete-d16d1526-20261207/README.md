# d16 VaultViewModel deletion heap supplement

Candidate-bound supplemental evidence for `d16d1526` / tree `da06f9a5`, associated with canonical capture `3d40a43e-33b4-43fd-9bf4-a2c959488763`. This is a separate `heapAudit` instrumentation run, not part of the canonical coverage capture.

`vaultViewModelDeleteClearsSyntheticListedItemOwners` passed 1/1 on Xiaomi Mi A2/API 29 and AOSP ATD/API 35. It creates a synthetic encrypted database, obtains `VaultService` through the production `vaultModule` binding, then exercises `VaultViewModel` list load and delete. Exact source/build hashes are in `heap-evidence-manifest.json`; JUnit reports and sanitized heap analyses are included.

At both devices, title, payload, and CRDT marker arrays are strongly rooted while the list item is active, and none are strongly rooted after deletion or at terminal. The positive-control owner remains rooted at every checkpoint. Some unrooted marker matches remain with unknown origin. This does not establish byte-level zeroization or physical, database/WAL, native, or provider erasure.

Raw HPROFs and the expected-marker dictionary are excluded. Their hashes, sizes, restricted path and ACL are recorded in the manifest.
