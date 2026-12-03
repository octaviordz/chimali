# T168 candidate e3ea020 heap evidence: API 29 and API 35

**Candidate:** `e3ea020ad9e2610af0a0d21e9754615f0ec18751`  
**Tree:** `53b4aa7e157181780fe75cd285e9dd16c8838448`  
**Capture date:** 2026-12-03  
**Disposition:** Supplemental candidate-bound evidence for independent review; T168 remains open.

## Scope and provenance

Ten isolated, synthetic-only `heapAudit` instrumentation runs were executed from the exact candidate checkout: five lifecycle cohorts on the physical Xiaomi Mi A2 (Android 10 / API 29) and the same five on an Android 15 / API 35 x86_64 Android Test Orchestrator emulator. Each accepted run reports `OK (1 test)`, instrumentation exit code 0, and no collector cleanup errors. The runs produced 40 checkpoint HPROFs. Both isolated audit packages were uninstalled from both devices after capture, and package absence was verified.

The exact candidate APK, test APK, test source, collector script, inspector source and compiled inspector class are SHA-256 bound in `heap-evidence-manifest.json`. Inspector source matches SHA-256 `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`; the fresh JDK 25 compilation is separately bound there. Shark 2.14 was used to search exact synthetic marker values in heap `String`, `char[]` and `byte[]` objects, then compute reachability from HPROF GC roots through instance fields, object-array elements and static fields. `java.lang.ref.Reference.referent` edges are excluded. The copied `*.heap-analysis.txt` files contain marker indices and object/root paths, not marker values.

One initial API 29 invocation used an unqualified test class name. AndroidX rejected it before any checkpoint or marker dictionary was captured; it produced no HPROF and is excluded from the ten successful runs. The corrected fully qualified invocations passed. This attempt is recorded in the manifest for auditability.

The positive control had 2 strongly reachable matches in all 40 dumps; total positive-control matches were 2 or 3 depending on checkpoint. This shows that the root traversal detected the known rooted control in these dumps, without demonstrating complete heap visibility.

## Results

The table reports sensitive synthetic marker matches and strong-root reachability. Marker values are omitted. “Active rooted types / matches” counts sensitive marker categories with at least one reachable match. Disposal/deletion and terminal hits with zero rooted matches remain in the managed heap dump but have no path from the inspector's enumerated roots.

| API / device | Cohort | Marker types | Active rooted types / matches | Disposal/deletion matches / rooted | Terminal matches / rooted | Baseline matches / rooted |
|---|---|---:|---:|---:|---:|---:|
| API 29 Mi A2 physical | mnemonic | 4 | 3 / 3 | 4 / 0 | 2 / 0 | 0 / 0 |
| API 29 Mi A2 physical | passkey | 5 | 5 / 8 | — | 33 / 0 | 0 / 0 |
| API 29 Mi A2 physical | vaultdelete | 3 | 3 / 3 | 15 / 0 | 15 / 0 | 9 / 0 |
| API 29 Mi A2 physical | vaultdetail | 7 | 7 / 7 | 21 / 0 | 21 / 0 | 0 / 0 |
| API 29 Mi A2 physical | vaultpayload | 21 | 21 / 21 | 126 / 0 | 126 / 0 | 0 / 0 |
| API 35 ATD emulator | mnemonic | 4 | 3 / 3 | 12 / 0 | 10 / 0 | 0 / 0 |
| API 35 ATD emulator | passkey | 5 | 5 / 8 | — | 31 / 0 | 0 / 0 |
| API 35 ATD emulator | vaultdelete | 3 | 3 / 3 | 24 / 0 | 24 / 0 | 9 / 0 |
| API 35 ATD emulator | vaultdetail | 7 | 7 / 7 | 21 / 0 | 21 / 0 | 0 / 0 |
| API 35 ATD emulator | vaultpayload | 21 | 21 / 21 | 126 / 0 | 126 / 0 | 0 / 0 |

Across both devices, every cohort showed the expected synthetic values reachable during its active owner state: mnemonic 3/4 marker types, passkey 5/5, vault detail 7/7, vault payload 21/21, and vault deletion 3/3. At each captured disposal/deletion checkpoint and each terminal checkpoint, the inspector found zero sensitive synthetic matches reachable from the enumerated strong roots. Terminal dumps still contain unrooted synthetic marker matches in every cohort. Those matches have unknown origin and no reported strong-root path. Vault deletion also has unrooted marker matches in both baseline dumps (9 each), so post-deletion match counts cannot be attributed to a retained production object.

The evidence supports only the finding that the tested synthetic values were no longer strongly reachable through the inspector's enumerated managed-heap edges at those checkpoints. It does not establish zeroization or secure deletion.

## Limits and review instructions

- These are synthetic values in the `heapAudit` test variant; no real credentials or vault contents were used.
- The captures cover two Android environments and five explicit test owners, not every row in the 348-row candidate crosswalk. The reviewer must decide applicability row by row and may leave unsupported evidence unresolved.
- The results do not establish byte erasure, secure deletion, absence from unrooted heap memory, native/provider/OS buffers, process-death cleanup, production signing/R8 behavior, or behavior on other OEM/runtime destinations.
- The positive control validates that the inspector can find a known rooted object in these dumps; it does not validate complete visibility into ART, native memory, provider state, or all possible references.
- Raw HPROFs, marker dictionaries, capture summaries and instrumentation transcripts remain outside Git at `D:\temp\SEC065-heap-audit-candidate-e3ea020-20261203`, with inheritance disabled and an explicit ACL limited to the local operator and `NT AUTHORITY\SYSTEM`. They are not copied into this packet. `heap-evidence-manifest.json` records every HPROF and marker-dictionary digest. The reviewer needs controlled access to the raw folder to independently rerun marker analysis.
- The candidate's 348-row response CSV and overall disposition remain unchanged by this author supplement. The reviewer must record any row-specific reassessment separately. This evidence does not transfer earlier candidate review and does not close T168.

## Files

- `heap-evidence-manifest.json` — candidate, test/build/tool hashes, device/run metadata, and digest/count for all 40 raw HPROFs, marker dictionaries, sanitized analysis outputs, and the author row map.
- `heap-evidence-row-map.csv` — author-prepared navigation aid for 15 candidate source rows, bound to e3 source hashes and run IDs. It contains no reviewer disposition and does not replace independent applicability review.
- `*.heap-analysis.txt` — sanitized analysis output for each HPROF; marker values are not included.
