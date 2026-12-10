# T168 Independent Security Review Disposition — Candidate `3e971cb2`

- **Reviewer / role:** Independent Security Reviewer (Antigravity)
- **Review date:** 2026-12-09
- **Candidate commit / tree:** `3e971cb2c2bfb750155ce1d9bb8905bd06855aa2` / `e20f7edcba2f2eb6ae40e843a37fd2d4292b6c42`
- **Capture run:** `457aa80b-15a6-453f-b701-c0819e8acae7` (API 35 Android Test ATD; 312 suite entries, 1,982 recorded cases, 1,977 passed, 5 skipped in `LeakCanaryMnemonicOwnerTest`, 0 failures/errors; repo instruction coverage 68.458%)
- **Target baseline:** `f1fd56baf8641cea99edc7fafa8725fdda21044c` / accepted transformed target run `5826020c-430c-4dc2-82cd-3bee8014a5ae` (AGP 9.5.1; `:core:bluetooth` removed)
- **Prior candidate review:** `fa7073bcfef3d70b720731574c7ea66fe7136f89` (242 `Accepted with limitations` / 106 `Unresolved`, overall `Pending`)
- **Overall disposition:** `Pending` (T168 remains open; `TransformedTargetComparisonOnly`, `promotion_eligible: false`, `publication: Pending`, `integration: Unverified`)

## Row Tallies

| Artifact | Disposition | Count | Delta vs `fa7073bc` (242 / 106) |
|---|---|---:|---:|
| `review-response-completed.csv` | `Accepted with limitations` | 249 | +7 |
| `review-response-completed.csv` | `Unresolved` | 99 | -7 |
| **Main Response Total** | | **348** | **0** |
| `removed-row-response-completed.csv` | `Accept carry-forward` (`Accepted with limitations`) | 6 | 0 |

## Preserved Limitations & Open Gates

- **99 rows remain `Unresolved`** (including `U-PREF-PROTO-SEED-001` where `.proto` remains unwired in Gradle, `U-FIDO-ASSERTION-OBJECT-001`, and `U-FIDO-AUTH-PROMPT-STATE-OWNER-001`).
- **Preference migration & mutable-byte limits (`U-PREF-MODEL-001`, `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`):** Legacy `encryptedWalletSeed` (field 3) is read once during migration as an immutable `String` before clearing to `""`; DataStore retains `ByteArray` snapshot copies of `encryptedWalletSeedCiphertext` until overwritten/GC'd; physical-media/WAL/heap erasure and production R8/signing remain unverified.
- **Heap cohort limits (`heap-cohort-review-supplement.md`, 40 HPROFs across API 29 & API 35):** All 5 cohorts had 0 strongly rooted target matches at terminal with positive control `3/2` rooted, but unrooted target matches of unknown origin remain (`10`, `32–34`, `21`, `126`, `24`), no GC was forced, and byte-level zeroization, ART/native/provider/OS erasure, SQLite/WAL/media erasure, and production R8/signing are not established.
- **Capture & target limits:** 5 `LeakCanaryMnemonicOwnerTest` methods remain skipped in standard `androidTest`; post-capture `run-as: unknown package: com.chimali.fido2.test` cleanup warning persists; comparison is `TransformedTargetComparisonOnly`; `promotion_eligible` is `false`, `publication` is `Pending`, and `integration` is `Unverified`.
