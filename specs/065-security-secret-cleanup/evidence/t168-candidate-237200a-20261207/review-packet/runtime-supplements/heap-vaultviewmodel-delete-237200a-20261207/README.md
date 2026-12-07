# Vault deletion heap evidence — candidate 237200a

Candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`; canonical capture `8910af3d-9b5a-425b-8361-8f276f6748b6`. This is a separate synthetic `heapAudit` procedure, not part of the canonical coverage capture.

`vaultViewModelDeleteClearsSyntheticListedItemOwners` passed 1/1 on the physical Xiaomi Mi A2/API 29 and 1/1 on AOSP ATD/API 35. Each run captured baseline, active, deleted and terminal HPROFs. Both devices showed the three synthetic target markers strongly rooted while active and none strongly rooted after deletion or at terminal. The positive control remained strongly rooted at every checkpoint. Unrooted matches remain and their origin is unknown.

Exact source, build APK digests, harness, collector, analyzer and report bindings are in `evidence-manifest.json`. Raw HPROFs and expected-marker dictionaries are excluded from this packet and remain at `D:\temp\SEC065-heap-candidate-237200a-20261207` under an ACL limited to the current user and SYSTEM. APKs are not included.

This evidence supports narrow reassessment of `U-VAULT-ITEM-MUTABLE-OWNER-001`, `U-VAULT-LIST-STATE-OWNER-001`, and `U-VAULT-REPOSITORY-READ-OWNER-001`. It does not prove byte-level zeroization, all heap copies, database/WAL/native/provider or physical-media erasure. Author-generated; independent reviewer disposition is required.
