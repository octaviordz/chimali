# Candidate-bound heap supplement: VaultViewModel deletion (0de1089)

This evidence supplements, and does not modify, the sealed T168 candidate packet `../t168-candidate-0de1089-20261207/`. It is bound to candidate commit `0de10891578078bb1f527f825dcfa5c97d3b78af`, tree `1a6f7faf618622be1eddb57a4f1a0a307ff0ef37`.

## Test and procedure

`com.chimali.LeakCanaryMnemonicOwnerTest#vaultViewModelDeleteClearsSyntheticListedItemOwners` passed 1/1 on physical Xiaomi Mi A2/API 29 and Android ATD/API 35. The exact candidate `heapAudit` target and test APK digests are in `evidence-manifest.json`. Four checkpoint HPROFs per device were captured by the candidate-bound heap capture procedure: baseline, active, deleted, terminal. Each run has exit code 0 and no capture cleanup errors. Instrumentation transcripts and capture summaries are included. The same method was also invoked via the candidate worktree's `:app:connectedHeapAuditAndroidTest` task on both connected devices; the task exited 0.

The current candidate `HeapMarkerInspector.java` was compiled from source and used with Shark 2.14 to analyze all eight HPROFs. The compiled analyzer class digest is recorded in the manifest. Raw HPROFs and marker dictionaries stay outside Git in the ACL-restricted directory named in the manifest. Only hashes, counts, marker categories, and object owner paths appear in the packet.

## Findings

- On both devices, all three synthetic target markers were found strongly rooted at the active checkpoint.
- At deleted and terminal checkpoints on both devices, each target marker had zero strongly rooted matches. The positive control remained strongly rooted at every checkpoint.
- Target marker occurrences still exist in the dumps without a strong GC-root path; their origin is unknown.

This is evidence for release of the tested `VaultViewModel`/listed-item owner path after a real delete intent in a synthetic `heapAudit` cohort. It does not establish byte-level zeroization or absence from unrooted heap memory. It also does not establish production R8/signing, native/provider/OS storage cleanup, process-death cleanup, WAL or physical-media erasure, or behavior for real user secrets.

## Review request

See `review-followup.md`. The independent reviewer should reconsider only the applicable candidate row(s), especially `U-VAULT-ITEM-MUTABLE-OWNER-001`, with the scope and limits above. This supplement makes no reviewer disposition. The original 348-row candidate response remains blank and T168 remains open.

## Verification

From the repository root run:

```powershell
python specs/065-security-secret-cleanup/evidence/t168-heap-vaultdelete-0de1089-20261207/verify-heap-followup.py
```

The verifier checks candidate/source identities, build and raw evidence digests, ACL limits, all eight reports and checkpoint assertions, and confirms no raw HPROF or marker dictionary is included. `SHA256SUMS.txt` lists every supplement file except itself.
