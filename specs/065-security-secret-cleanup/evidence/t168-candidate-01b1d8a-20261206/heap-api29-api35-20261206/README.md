# T168 candidate 01b1d8a heap evidence: API 29 and API 35

**Candidate:** `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca`  
**Tree:** `5e9342d1a4030efc643a985853cf1d85e5bce902`  
**Capture date:** 2026-12-06  
**Disposition:** Candidate-bound supplemental evidence for independent review; T168 remains open.

## Scope and provenance

Ten isolated synthetic-only `heapAudit` instrumentation runs completed: five cohorts on the physical Xiaomi Mi A2 (Android 10 / API 29) and the same five on an Android 15 / API 35 Android Test Orchestrator emulator. Each successful run reports `OK (1 test)`, exit code 0, and no collector cleanup errors. The runs produced 40 checkpoint HPROFs.

The exact candidate APK, test APK, test source, capture script, inspector source and compiled inspector class, Shark 2.14 jar, device/run identities, and HPROF/marker/analysis digests are recorded in `heap-evidence-manifest.json`. The inspector searches exact synthetic marker values in heap `String`, `char[]` and `byte[]` objects and computes reachability from recorded HPROF GC roots through instance fields, object arrays and static fields. `java.lang.ref.Reference.referent` edges are excluded. Analysis reports contain marker indexes/counts and root paths, not marker values.

An initial API 29 vault-detail invocation used `Class.method` instead of `Class#method`; it produced no checkpoint, HPROF, or marker dictionary and is excluded. The corrected retry passed. The manifest records this excluded attempt.

## Results

The table reports sensitive synthetic marker matches and strong-root reachability. “Active rooted types / matches” counts marker categories with at least one reachable match at the active checkpoint. Disposal/deletion and terminal hits with zero rooted matches remain in the managed heap dump but have no path from the inspector’s enumerated roots. Positive controls had two rooted matches in each dump (with two or three total matches), demonstrating detection of the known rooted control but not complete ART/native visibility.

| API / device | Cohort | Marker types | Active rooted types / matches | Disposal/deletion matches / rooted | Terminal matches / rooted | Baseline matches / rooted |
|---|---|---:|---:|---:|---:|---:|
| API 29 Mi A2 physical | mnemonic | 4 | 3 / 3 | 4 / 0 | 2 / 0 | 0 / 0 |
| API 29 Mi A2 physical | passkey | 5 | 5 / 8 | 0 / — | 33 / 0 | 0 / 0 |
| API 29 Mi A2 physical | vaultdelete | 3 | 3 / 3 | 15 / 0 | 15 / 0 | 9 / 0 |
| API 29 Mi A2 physical | vaultdetail | 7 | 7 / 7 | 21 / 0 | 21 / 0 | 0 / 0 |
| API 29 Mi A2 physical | vaultpayload | 21 | 21 / 21 | 126 / 0 | 126 / 0 | 0 / 0 |
| API 35 ATD emulator | mnemonic | 4 | 3 / 3 | 12 / 0 | 10 / 0 | 0 / 0 |
| API 35 ATD emulator | passkey | 5 | 5 / 8 | 0 / — | 31 / 0 | 0 / 0 |
| API 35 ATD emulator | vaultdelete | 3 | 3 / 3 | 24 / 0 | 24 / 0 | 9 / 0 |
| API 35 ATD emulator | vaultdetail | 7 | 7 / 7 | 21 / 0 | 21 / 0 | 0 / 0 |
| API 35 ATD emulator | vaultpayload | 21 | 21 / 21 | 126 / 0 | 126 / 0 | 0 / 0 |

Across both devices, each cohort showed expected synthetic values reachable during its active owner state (mnemonic 1/1 marker type; passkey 5/5; vault detail 7/7; vault payload 21/21; vault deletion 3/3). At disposal/deletion checkpoints and terminal checkpoints, the inspector found zero sensitive synthetic matches reachable from enumerated strong roots. Terminal dumps still contain unrooted matches in every cohort. Their origin is unknown and they are not evidence of retained production owners. Vault-deletion baseline dumps also contain unrooted marker matches.

## Limits and review instructions

- These are synthetic values in the isolated, debuggable `heapAudit` test variant; no real credentials or vault contents were used.
- Results cover five explicit test owners on two Android environments; they do not resolve the 348-row independent review. The reviewer must assess applicability row by row.
- Zero rooted matches do not establish byte zeroization, absence from unrooted heap memory, native/provider/OS cleanup, process-death cleanup, production R8/signing behavior, or storage/physical-media erasure.
- Positive controls show the analyzer can find a known rooted object in these dumps; they do not establish complete visibility into ART, native memory, provider state, or all references.
- Raw HPROFs, marker dictionaries, capture summaries and instrumentation transcripts remain outside Git at `D:\temp\SEC065-heap-candidate-01b1d8a-20261206`, with inheritance disabled and access limited to the local operator and `NT AUTHORITY\SYSTEM`. They are not copied here. Reviewers who need to independently rerun marker analysis require controlled access to that restricted directory.
- The existing reviewer template remains unchanged and blank. This evidence does not transfer prior-candidate dispositions and does not close T168.

## Files

- `heap-evidence-manifest.json` — candidate, build/tool hashes, device/run metadata, and digest/count for all 40 raw HPROFs, marker dictionaries, sanitized reports, and cleanup results.
- `*.heap-analysis.txt` — sanitized output for each HPROF; exact marker values and raw HPROFs are omitted.
