# T168 Exact Candidate Heap Capture — `b8859f87`

Date: 2026-12-02 UTC
Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
Candidate tree: `21a4afea277fba8833bb51625c66d135eed7beea`

## Capture identity and method

The five synthetic `LeakCanaryMnemonicOwnerTest` cohorts were built from a clean detached checkout at the exact candidate commit/tree above. The checkout was clean before build. The app and instrumentation APKs were installed under isolated package names `com.chimali.heapaudit` and `com.chimali.heapaudit.test`; neither package was installed before the run, and both were uninstalled after capture on both devices. Post-uninstall `pm path` checks returned no paths.

| Input | Identity |
|---|---|
| `app/build.gradle.kts` candidate SHA-256 | `fe3060c492969a96ea0f162336a83d0e22a0a3739c755f80c61db62c8c33a31a` |
| `LeakCanaryMnemonicOwnerTest.kt` candidate SHA-256 | `370f79fe621baa207690b4e98166b01ebb49da7bd4bf8e22396b9197c1659c2c` |
| Target `app-heapAudit.apk` SHA-256 | `ff8c09b75aada2dc49cbef94ad9f27fe4b43bd6dc1067c55710a99511ee3b8c8` |
| Test `app-heapAudit-androidTest.apk` SHA-256 | `8cb6a5028f22fc1b377adbbdeb988b43856e98a1122d8c7945f937144ad5cff8` |
| Reference-aware `HeapMarkerInspector.java` SHA-256 | `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22` |
| Capture helper | trusted harness commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6`; SHA-256 `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2` |

The target build passed with `:app:assembleHeapAudit`; the instrumentation APK build passed with `-PchimaliTestBuildType=heapAudit :app:assembleHeapAuditAndroidTest`. The selected `heapAudit` variant is debuggable, unminified and uses synthetic data. It does not validate production signing or production R8 behavior.

## Device results

Each of the five tests passed once on the physical Xiaomi Mi A2 (API 29) and once on the API 35 Android ATD emulator. Each run captured every checkpoint in the instrumentation protocol: 20 HPROFs per device and 40 total. All ten instrumentation summaries report `OK (1 test)`.

| Synthetic cohort | API 29 Mi A2 | API 35 ATD | Checkpoint results on both devices |
|---|---:|---:|---|
| Mnemonic / recovery (4 target slots) | 5/5 checkpoints | 5/5 checkpoints | Baseline 0/4; derivation 0/4; active 3/4; disposed 0/4; terminal 0/4 |
| Passkey identity (5 target slots) | 3/3 checkpoints | 3/3 checkpoints | Baseline 0/5; active 5/5; terminal 0/5 |
| Vault note (7 target slots) | 4/4 checkpoints | 4/4 checkpoints | Baseline 0/7; active 7/7; disposed 0/7; terminal 0/7 |
| Vault password / card (21 target slots) | 4/4 checkpoints | 4/4 checkpoints | Baseline 0/21; active 21/21; disposed 0/21; terminal 0/21 |
| Vault repository deletion (3 target slots) | 4/4 checkpoints | 4/4 checkpoints | Baseline 0/3; active 3/3; deleted 0/3; terminal 0/3 |

Reference-aware analysis completed for all 40 HPROFs with empty error outputs. The synthetic positive control was strongly reachable in 40/40 captures. The counts report target marker slots with at least one strong Java-heap path; unrooted exact matches, if present, have unknown origin and lifetime.

## Restricted raw artifacts

Raw HPROFs, expected-marker dictionaries, instrumentation transcripts, APKs and full object-path analysis remain outside Git in operator/SYSTEM-only, inheritance-disabled directories:

- API 29: `C:\Users\octav\AppData\Local\Chimali\SEC065-heap\t168-b8859f87-api29-20261202\SHA256SUMS.txt` — 91 entries, zero mismatches; manifest SHA-256 `dd1d1f50d7059f3e63f8dc4bd73147dbccffdd84f9d81e795bbe08c326decc2a`.
- API 35: `C:\Users\octav\AppData\Local\Chimali\SEC065-heap\t168-b8859f87-api35-20261202\SHA256SUMS.txt` — 84 entries, zero mismatches; manifest SHA-256 `4284fd745dec605e5710e5b0948621d6b8ead71d42d6aaa71f6b2f2cb41a56f7`.

The full raw evidence should be reviewed through controlled access to those directories. The sanitized analysis summaries and this report are candidate-bound review material; raw HPROFs are not committed.

## Scope limits and reviewer use

These captures provide exact-b8859 candidate evidence for the five named synthetic cohorts, so review of those heap rows no longer depends on carrying forward f7 HPROFs by source equivalence. They do not automatically close any of the 347 independent-review rows. They establish only strong Java-heap reachability at the stated test checkpoints; they do not prove zeroization, absence of all copies, native/provider/Keystore/database/page-cache or media erasure, physical erasure, real-secret behavior, production signing/R8 behavior, or behavior on other devices and OS versions. The reviewer must reassess applicability and disposition against this exact candidate and preserve those limits.
