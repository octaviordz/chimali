# T168 Reference-Aware Heap Analysis Correction

**Candidate:** `15473c612ff89c472805f945170854afad6d0bc3`  
**Candidate tree:** `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`  
**Corrected external analyzer source SHA-256:** `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`  
**Analysis date:** 2026-12-01

## Reason for correction

The first-pass heap inspector traversed every `HeapField` as a strong edge. It therefore followed `referent` fields declared by `java.lang.ref.Reference`, including weak-reference paths used by Cleaner/Keystore internals. A path through a weak reference does not establish strong reachability from a Java heap root. The initial API 29 report consequently misclassified two mnemonic marker slots as rooted at disposal and terminal checkpoints and described them as a provider-associated retained copy. That provider-retention interpretation is withdrawn. Original output files remain preserved in the restricted evidence directories for audit history; the corrected `*_strong_analysis.txt` outputs supersede them.

The corrected inspector skips a field only when its name is `referent` and its declaring class is exactly `java.lang.ref.Reference`. It then recomputes root reachability from the HPROF roots. This change does not alter the captured APKs, tests, HPROFs, or expected marker dictionaries.

## Reanalysis scope and validation

All 32 retained candidate-bound HPROFs were reanalyzed: 16 from the physical Xiaomi Mi A2/API 29 and 16 from the API 35 ATD emulator. Each cohort includes baseline, active, disposal where applicable, and terminal checkpoints for four synthetic secret-lifecycle cohorts. The reanalysis produced 32 output files and zero nonempty error files. Every capture retained the positive-control marker in three heap objects, two strongly reachable from roots; this confirms the root traversal was active in each capture.

The table counts marker slots with at least one strongly reachable exact marker match, over the target marker slots for that cohort. API 29 and API 35 produced the same results:

| Cohort | Baseline | Active | Disposed | Terminal |
|---|---:|---:|---:|---:|
| Mnemonic/recovery (4 slots) | 0/4 | 3/4 | 0/4 | 0/4 |
| Passkey identity (5 slots) | 0/5 | 5/5 | — | 0/5 |
| Vault note (7 slots) | 0/7 | 7/7 | 0/7 | 0/7 |
| Vault password/card (21 slots) | 0/21 | 21/21 | 0/21 | 0/21 |

Exact marker byte/string matches can still occur in unrooted objects at some checkpoints. Their origin and lifetime are unknown. This analysis does not establish zeroization, complete heap absence, native/provider/database/page-cache erasure, or physical erasure. It only reports Java heap strong reachability at the captured moments for these synthetic test inputs and devices.

## Artifact integrity and access

The restricted API 29 directory is `D:\SEC065-heap-t168-candidate-15473c6-api29-20261201`; its regenerated 97-entry `SHA256SUMS.txt` has zero missing files or digest mismatches and SHA-256 `e8298f14604bbf6bd5d3b841f896d4032a050d4d24d784b127198cf0c50e9bc9`.

The restricted API 35 directory is `D:\SEC065-heap-t168-candidate-15473c6-20261201`; its 95-entry `SHA256SUMS.txt` has zero missing files or digest mismatches and SHA-256 `331d7c5a41dcace2151a8d72df99bce7e5d282e34136c83d66553945315cefd7`.

Both directories retain original and corrected analysis outputs, disable inherited ACLs, and grant Full Control only to the current operator and SYSTEM. Raw HPROFs and marker dictionaries remain outside Git. Reviewers need controlled access to inspect them.

## Reviewer action and disposition boundary

Please reassess `U-APP-MNEMONIC-LEAK-TEST-001` using the corrected API 29 and API 35 analysis. The reviewer should explicitly acknowledge that the earlier API 29 provider-retention interpretation was invalid because the path traversed a weak-reference edge, then state whether the corrected evidence changes that row's disposition or accepted limitations. The original completed 347-row response, its **Do not approve** disposition, and all other row dispositions remain unchanged unless a reviewer records a candidate-specific reassessment. This correction alone does not close T168.

## Related records

- `t168-candidate-api29-heap-follow-up-20261201.md` — corrected API 29 report and focused reviewer request.
- `t168-candidate-runtime-heap-clipboard-evidence-20261201.md` — candidate runtime/heap addendum with correction notice.
- `t168-independent-review-follow-up-candidate-15473c6-20261201.md` — reviewer handoff requesting reassessment.
