# T168 Exact-Candidate Physical API 29 Heap Follow-Up — Corrected Analysis

**Candidate:** `15473c612ff89c472805f945170854afad6d0bc3`  
**Candidate tree:** `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`  
**Device:** physical Xiaomi Mi A2, Android 10 / API 29, build `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`  
**Run set:** `t168api29mnemonic1201`, `t168api29passkey1201`, `t168api29vaultnote1201`, `t168api29vaultpayload1201`

> **Correction:** The first-pass analysis below initially treated a path through `java.lang.ref.Reference.referent` as a strong root path and reported mnemonic matches as provider-retained. That was an analyzer defect: `referent` is a weak-reference edge and does not establish strong reachability. The original analyzer output is preserved in the restricted evidence directory, but its provider-retention interpretation is withdrawn and superseded by the reference-aware reanalysis recorded here and in `t168-reference-aware-heap-analysis-correction-20261201.md`.

## Capture and analysis

The exact candidate `heapAudit` APK pair was installed and each of the four synthetic lifecycle instrumentation tests passed individually (`OK (1)`). The app APK SHA-256 is `0415bbd6b2f789b471647e18c4ab53de3689af10d4a6b8484ef4d712926f0829`; the instrumentation APK SHA-256 is `119d31e852f9417c0921351cd88ea40856d18e5c1c96df70c07896939aa50f46`. Both match the retained candidate artifact manifest. Candidate inspector source SHA-256 is `d5f4ba6dc3b1798a3d1b9345cfc1ede50de23c4b0301d98266c36d896ab10036`; the corrected reference-aware reanalysis tool SHA-256 is `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`.

Sixteen HPROFs (baseline, active, disposal and terminal checkpoints as applicable) were reanalyzed with the reference-aware tool. It does not traverse a `referent` field declared by `java.lang.ref.Reference` when computing strong reachability. All 16 analyses completed without errors, and every capture found the positive-control marker in three objects, two strongly reachable from Java heap roots. Rooted counts below are the number of synthetic marker slots with at least one strongly reachable match divided by the number of target marker slots. The analyzer's `rooted` field counts matching heap objects, so more than one rooted object can occur in a marker slot.

| Cohort | Baseline | Active | Disposed | Terminal |
|---|---:|---:|---:|---:|
| Mnemonic/recovery (4 slots) | 0/4 | 3/4 | 0/4 | 0/4 |
| Passkey identity (5 slots) | 0/5 | 5/5 | — | 0/5 |
| Vault note (7 slots) | 0/7 | 7/7 | 0/7 | 0/7 |
| Vault password/card (21 slots) | 0/21 | 21/21 | 0/21 | 0/21 |

After correcting the reference-edge handling, the API 29 mnemonic counts match the API 35 counts: no target marker slots had strongly reachable matches at disposed or terminal checkpoints. The previously reported `android.security.KeyStore$OperationPromise` / `OperationResult.output` paths passed through `java.lang.ref.Reference.referent`; they are not strong paths and do not establish a rooted provider copy. The earlier provider-retention interpretation is withdrawn. This reanalysis establishes only Java heap strong reachability at the captured checkpoints; it does not prove zeroization, complete heap absence, native/provider/database/page-cache behavior, or physical erasure.

Passkey and both Vault cohorts had no rooted target marker slots after their terminal lifecycle steps. Exact marker matches remained in unrooted heap objects in some captures; their origin and lifetime are unknown. The HPROFs establish Java-heap reachability only at their capture points. They do not establish zeroization, complete heap absence, native/provider/database/page-cache behavior, or physical erasure.

## Restricted artifacts

Raw HPROFs, expected-marker dictionaries, original and corrected analyzer output, instrumentation output, and capture summaries remain outside the repository at `D:\SEC065-heap-t168-candidate-15473c6-api29-20261201`. Its regenerated 97-entry `SHA256SUMS.txt` manifest has zero mismatches and SHA-256 `e8298f14604bbf6bd5d3b841f896d4032a050d4d24d784b127198cf0c50e9bc9`. The directory disables inherited ACLs and grants Full Control only to the current operator and SYSTEM. The raw files are not included in Git; reviewers must use controlled access to inspect them.

The synthetic `com.chimali.heapaudit` and `com.chimali.heapaudit.test` packages were removed from the Mi A2 after capture. No production application data or shared Keystore aliases were changed by cleanup.

## Independent reassessment requested

Please reassess `U-APP-MNEMONIC-LEAK-TEST-001` against the corrected physical API 29 and API 35 analyses. Explicitly acknowledge that the initial API 29 provider-retention interpretation was invalid because the path traversed a weak reference. State whether this correction changes the row's disposition or accepted limitations, with evidence basis. Do not infer provider erasure, general API 29 behavior, or release readiness from these captures. Preserve the original 347-row response and its **Do not approve** disposition; this correction requests a focused reviewer reassessment and does not close T168.
