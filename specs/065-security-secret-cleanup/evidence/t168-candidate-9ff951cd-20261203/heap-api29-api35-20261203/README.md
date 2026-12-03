# T168 candidate 9ff951cd heap evidence: API 29 and API 35

**Candidate:** `9ff951cd194e9883a97ab763e7f89abd9a3bc3e9`  
**Tree:** `f22c9ac3bc5a7dded22b2fc1c13273d9eaf77a1c`  
**Capture date:** 2026-12-03  
**Disposition:** Supplemental candidate-bound evidence for independent review; T168 remains open.

## Scope and provenance

Ten isolated, synthetic-only `heapAudit` instrumentation runs were executed from the exact candidate checkout: five lifecycle cohorts on the physical Xiaomi Mi A2 (Android 10 / API 29) and the same five on an Android 15 / API 35 x86_64 ATD emulator. Each focused instrumentation run reports `OK (1 test)`, exit code 0, with no collector cleanup errors. The runs produced 40 checkpoint HPROFs. Both isolated audit packages were uninstalled from both devices after capture, and package absence was verified. The candidate target APK, test APK, test source, collector script, inspector source and compiled inspector class are SHA-256 bound in `heap-evidence-manifest.json`.

The candidate's `tools/security/HeapMarkerInspector.java` was compiled and run with LeakCanary Shark 2.14. It searches exact synthetic marker values in heap `String`, `char[]` and `byte[]` objects, then computes reachability from HPROF GC roots through instance fields, object-array elements and static fields. It excludes `java.lang.ref.Reference.referent` edges. The copied `*.heap-analysis.txt` files contain marker indices and object/root paths, but do not contain marker values. The positive control had exactly 2 strongly reachable matches in all 40 dumps; total match counts were 2 or 3 depending on checkpoint. This demonstrates that the root traversal detected the known rooted control, without implying complete heap visibility.

## Results

The table reports sensitive synthetic marker matches and strong-root reachability. Marker values are intentionally omitted. “Active rooted types” counts marker categories with at least one reachable match; terminal hits with zero rooted matches remain in the managed heap dump but have no path from the enumerated roots.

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

Across both devices, every cohort showed the expected synthetic values reachable during its active owner state: mnemonic 3/4 marker types, passkey 5/5, vault detail 7/7, vault payload 21/21, and vault deletion 3/3. The active paths lead through the expected ViewModel owners for mnemonic, passkey, vault detail and payload. In the deletion cohort, the active synthetic object is held by the explicit test owner `LeakCanaryMnemonicOwnerTest.heapAuditVaultDeleteItemOwner`; this is a test-only returned-state exercise, not a production UI owner.

At each captured disposal/deletion checkpoint and every terminal checkpoint, the inspector found zero sensitive synthetic matches reachable from the enumerated strong roots. However, terminal dumps still contain unrooted synthetic marker matches in every cohort: the match totals are shown in the table. These matches have unknown origin and no reported strong-root path. Vault deletion also has unrooted marker matches in both baseline dumps (9 each), so those post-deletion match counts cannot be attributed to a retained production object. This evidence supports only the narrower finding that the tested synthetic values were no longer strongly reachable through the inspector's enumerated managed-heap edges at those checkpoints.


`heap-evidence-row-map.csv` is an author-prepared navigation aid linking 15 related inventory usage IDs to the candidate-bound synthetic cohorts. It records source identity and explicit scope limits but makes no reviewer finding or disposition. It is not an exhaustive applicability decision: the reviewer still assesses all 347 rows independently, may reject any proposed relationship, and must leave unsupported evidence unresolved.
## Limits and review instructions

- These are synthetic values in the `heapAudit` test variant; no real credentials or vault contents were used.
- The captures cover two Android environments and five explicit test owners, not every row in the 347-row candidate crosswalk. The reviewer must decide applicability row by row.
- The results do not establish byte erasure, secure deletion, absence from unrooted heap memory, absence from native/provider/OS buffers, process-death cleanup, production signing/R8 behavior, or behavior on other OEM/runtime destinations.
- The positive control validates that the inspector can find a known rooted object in these dumps; it does not validate complete visibility into ART, native memory, provider state, or all possible references.
- Raw HPROFs, marker dictionaries, capture logs and per-run source instrumentation outputs remain outside Git at `D:\temp\SEC065-heap-audit-candidate-9ff951cd-20261203`, with an explicit ACL limited to the local operator and `NT AUTHORITY\SYSTEM`. They are not copied into this packet. `heap-evidence-manifest.json` records every HPROF and marker-dictionary digest. The reviewer needs controlled access to the raw folder to independently re-run the marker analysis.
- The packet's 347-row response CSV and its pending disposition are unchanged. This supplement does not transfer any earlier candidate review and does not close T168.

## Files

- `heap-evidence-manifest.json` — exact candidate, test/build/tool hashes, device/run metadata and digest/count for all 40 raw HPROFs, marker dictionaries and analysis outputs.
- `*.heap-analysis.txt` — sanitized output for each HPROF; no marker values.