# Exact-Candidate Heap Follow-up: VaultViewModel Deletion

This supplement binds the `VaultViewModel` deletion-owner cohort to candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f`, tree `aeed8e59a53375f9da513773564584bb4ac2cd26`. Its candidate capture is `4fb9a9c4-3022-42bf-a643-c39ee818afc4`; the canonical comparison is against published target run `5826020c-430c-4dc2-82cd-3bee8014a5ae` and remains `TransformedTargetComparisonOnly`.

## Test and observations

`vaultViewModelDeleteClearsSyntheticListedItemOwners` passed 1/1 with no failures, errors, or skips on physical Mi A2/API 29 and Android ATD/API 35. The test saves a synthetic vault entry, loads it into the actual `VaultViewModel`, stores that ViewModel in the isolated host Activity `ViewModelStore`, and dispatches the real delete intent. It checks that list-owned title characters and payload/CRDT byte buffers are cleared before the deleted checkpoint.

Four HPROFs per device were analyzed: baseline, active, deleted, and terminal. The active checkpoint found rooted synthetic values, and the positive control remained strongly rooted at every checkpoint. At deleted and terminal checkpoints, all three synthetic target markers had zero strongly rooted matches on both devices. Unrooted matches remain in the dumps and their origin is unknown.

The API 35 run first failed before any checkpoint because its exact audit APKs were not installed. That invocation produced no HPROFs or marker dictionary. After installing the candidate-built audit APKs, the same run ID completed all four checkpoints with a passing instrumentation result. Only the successful capture is bound in the manifest.

## Evidence and privacy

`evidence-manifest.json` binds both device reports, exact source and APK digests, capture script and analyzer digests, all eight raw HPROF digests, marker dictionary digests, and restricted raw directory ACL details. The HPROFs, marker dictionaries, and analyzer class remain in `D:\temp\SEC065-heap-candidate-a06cf640-20261206`; they are not included in this Git packet. The report files contain marker indexes and reachability counts, but no synthetic marker values.

Run `python verify-heap-followup.py` from this directory. The verifier checks exact-candidate source and capture identities, JUnit results, all raw file hashes, all eight sanitized analyses, positive-control reachability, deleted/terminal rooted-match counts, cleanup receipts, ACL restrictions, and that no HPROFs or marker dictionaries are present in the packet. `SHA256SUMS.txt` covers every packet file except itself.

## Limits

This is a synthetic-only `heapAudit` cohort on one API 29 device and one API 35 emulator. `heapAudit` is a debuggable audit build, not production R8/signing. Zero rooted matches do not prove byte-level zeroization or absence from unrooted heap memory; native/provider/OS, process-death, WAL, physical-media, or real-user-secret erasure is not established. This follow-up addresses the narrow prior review gap that the earlier repository-delete heap cohort did not exercise `VaultViewModel` deletion orchestration. T168 remains open.
