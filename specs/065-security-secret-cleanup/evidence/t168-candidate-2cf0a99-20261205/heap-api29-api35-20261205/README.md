# T168 candidate 2cf0a99 heap evidence (API 29 and API 35)

**Candidate:** `2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce`
**Tree:** `e31e5db2b5642527429d2e9aa5380389d98a961f`
**Coverage capture:** `d7160b74-d02b-4149-8a40-a119394ddae7`
**Capture date:** 2026-12-05
**Status:** Candidate-bound supplemental evidence for independent review. T168 remains open.

## Provenance and procedure

Ten isolated synthetic `heapAudit` instrumentation runs were executed from the exact 2cf0a99 checkout: five lifecycle cohorts on the physical Xiaomi Mi A2 (API 29) and the same five on an Android 15 API 35 Android Test Orchestrator emulator. All ten report `OK (1 test)`, exit code 0, and zero collector cleanup errors. The runs produced 40 HPROFs: baseline, active, disposal/deletion and terminal checkpoints, plus mnemonic derivation checkpoints. The isolated `com.chimali.heapaudit` target and `.test` packages were uninstalled from both devices and their absence verified after capture.

The exact target APK (`1af261ae8784b27ac6d1ac8999c19f224fee10e7556b676438865f782a244f50`), test APK (`15f90e7276516c941af4eadcf2c532af7bb74b6df79f8b2f0dac338e979857f6`), test source, collector, inspector source and compiled class are bound in `heap-evidence-manifest.json`. The inspector source SHA-256 is `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`; LeakCanary Shark 2.14 was used. It searches exact synthetic markers in `String`, `char[]` and `byte[]` values and follows recorded GC roots through instance fields, object arrays and static fields. `java.lang.ref.Reference.referent` edges are excluded. Sanitized analysis files report marker indices and class/root paths; they contain no marker values.

The candidate APKs differ in bytes from the preceding e3ea020 candidate, so prior heap captures are not reused. All 40 new HPROFs were analyzed against their per-run marker dictionaries. The positive-control marker had at least one strongly rooted match in every dump, confirming the inspector detected the known rooted control in each capture; this does not prove complete heap visibility.

## Results

`heap-results.csv` lists marker-entry counts and hashes for each checkpoint. In every cohort, expected synthetic values were strongly reachable while their test owners were active. At disposal/deletion and terminal checkpoints, there were zero strongly rooted synthetic matches in all five cohorts on both devices. Unrooted terminal matches remain across cohorts. Vault deletion also has unrooted synthetic matches in both baseline dumps, so post-deletion heap matches cannot be attributed to a retained production object.

These results support only the finding that the tested synthetic markers were not strongly reachable through the inspector's enumerated managed-heap edges at the captured disposal/deletion checkpoints. They do not establish zeroization or secure deletion.

| Device | Cohort | Active rooted marker entries | Disposal/deletion rooted synthetic matches | Terminal rooted synthetic matches |
| --- | --- | ---: | ---: | ---: |
| API 29 Mi A2 physical | mnemonic | 3 | 0 | 0 |
| API 29 Mi A2 physical | passkey | 5 | N/A | 0 |
| API 29 Mi A2 physical | vault deletion | 3 | 0 | 0 |
| API 29 Mi A2 physical | vault detail | 7 | 0 | 0 |
| API 29 Mi A2 physical | vault payload | 21 | 0 | 0 |
| API 35 ATD emulator | mnemonic | 3 | 0 | 0 |
| API 35 ATD emulator | passkey | 5 | N/A | 0 |
| API 35 ATD emulator | vault deletion | 3 | 0 | 0 |
| API 35 ATD emulator | vault detail | 7 | 0 | 0 |
| API 35 ATD emulator | vault payload | 21 | 0 | 0 |

## Limits

- All values were synthetic in the dedicated `heapAudit` test variant. No real credentials, seed phrases or vault contents were used.
- The API 35 result is from an emulator. Only API 29 is a physical handset. The coverage is limited to five explicit test owners and does not close the full 348-row review matrix.
- Unrooted terminal matches remain and have unknown origin. Heap dumps and this traversal do not establish byte erasure, absence from unrooted heap memory, native/provider/OS buffer cleanup, production R8 behavior, production signing, process-death cleanup, or behavior on other OEM/runtime destinations.
- The positive control validates detection of one known rooted object per dump, not complete ART or memory visibility.
- Raw HPROFs, marker dictionaries, capture summaries, logs, and compiled inspector remain outside Git at `D:\temp\SEC065-heap-audit-candidate-2cf0a99-20261205`. The directory has inheritance disabled and grants Full Control only to the local operator and `NT AUTHORITY\SYSTEM`. Reviewers need controlled access to independently rerun marker analysis.
- `heap-evidence-row-map.csv` is an author-prepared navigation aid for 15 source usages; it contains no reviewer disposition. Independent applicability and row-level disposition remain required.
- This supplement does not change the 348-row response template or overall Pending disposition and does not transfer review from another candidate. T168 remains open.

## Files

- `heap-evidence-manifest.json` — exact candidate, APK/source/tool hashes, device/run metadata, and every raw HPROF, marker dictionary and analysis hash.
- `heap-evidence-row-map.csv` — navigation aid with candidate source hashes and relevant run IDs.
- `heap-results.csv` — sanitized checkpoint totals and HPROF digests.
- `*_heap-analysis.txt` — sanitized marker indices and object/root paths without marker values.
- `SHA256SUMS.txt` — hashes for every file in this supplement except the checksum file itself.
