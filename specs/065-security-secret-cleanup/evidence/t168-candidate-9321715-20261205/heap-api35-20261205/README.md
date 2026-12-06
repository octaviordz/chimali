# Candidate 9321715 API 35 heap supplement

This supplement records four successful synthetic heap cohorts on the API 35 AOSP ATD for exact candidate 93217150a2639b59cfc425922eb9e28996c28bf0 / tree ff52d8c8c27220b4bf4e83778bf36a0fea4824b5. All four tests passed with 15 checkpoints and zero collector cleanup errors. Two earlier passkey attempts crashed during target startup; after precompiling the installed test packages, the third attempt passed. The separate mnemonic disposal cohort remains incomplete.

## Successful cohorts and results

| Cohort | Successful checkpoints | Target strongly rooted while active | Target strongly rooted after cleanup | Positive control |
| --- | --- | ---: | ---: | --- |
| Vault repository delete | baseline, active, deleted, terminal | 3 of 3 marker kinds | 0 at deleted and terminal | 2 rooted at every checkpoint |
| Passkey identity disposal | baseline, active, terminal | 8 rooted objects across 5 marker kinds | 0 at terminal | 2 rooted at every checkpoint |
| Vault detail disposal | baseline, active, disposed, terminal | 7 of 7 marker kinds | 0 at disposed and terminal | 2 rooted at every checkpoint |
| Password/card payload disposal | baseline, active, disposed, terminal | 21 of 21 marker kinds | 0 at disposed and terminal | 2 rooted at every checkpoint |

Baseline target markers were not found. The vault deletion test uses the production VaultService and VaultDatabase resolved through Koin, deletes a synthetic item, verifies the database row is absent, and clears the retained item's mutable fields. The passkey and vault-detail tests exercise disposal through a ViewModelStore owner activity. The password/card test exercises disposal of synthetic payload owners.

The analyzer also found unrooted target-marker matches in the active or post-cleanup dumps for all four cohorts. Their origin is unknown. A zero strongly rooted count does not mean the bytes are absent from the heap.

## Incomplete API 35 attempts

The API 35 passkey cohort had two initial attempts that crashed during target app startup before any checkpoint. The successful third attempt followed package precompilation; the failed attempts remain recorded and excluded from results.

The API 35 activity-disposal mnemonic cohort remains incomplete. The initial attempt and retry 3 crashed before producing checkpoints. Retry 1 captured baseline and derivation only, then the collector timed out. Retry 2 also captured baseline and derivation only; instrumentation failed with TimeoutCancellationException while awaiting a 30-second test operation. None of the attempts completed the test or produced a disposal/terminal result. They are excluded from successful results and must remain unresolved.

## Limits

- These are synthetic heapAudit cohorts on one API 35 emulator, not physical-device or cross-OEM results.
- The mnemonic disposal path has no passing API 35 result. API 35 clipboard behavior is also unverified in its separate evidence.
- A zero strongly rooted match does not prove byte zeroization, absence from unrooted heap memory, physical erasure, or cleanup in native/provider/OS/storage layers.
- Test assertions and heap observations do not establish production R8 behavior, production signing, or caller-held references outside the controlled test.
- Raw HPROFs, marker dictionary contents, and controller output remain outside Git in the restricted local evidence directory. The manifest contains hashes and sanitized analysis counts only.

Capture provenance, hashes, and per-checkpoint counts are in heap-evidence-manifest.json.
