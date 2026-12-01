# T168 Candidate `0fef38a` API 35 Reference-Aware Heap Correction

**Candidate:** `0fef38a219f01d17fe438899b45caf523c5b033f`  
**Candidate tree:** `eef13cad10e47524ed318f00be5c1036ead71a09`  
**Device:** Android Test Device emulator, x86_64, API 35 (`emulator-5554`)  
**Corrected external analyzer source SHA-256:** `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`

## Correction to the original interpretation

The original API 35 analysis followed every heap instance field as a strong edge. It therefore followed `java.lang.ref.Reference.referent`, including Cleaner/ICU paths. Such a weak-reference path does not establish strong reachability from a Java GC root. The report's claim that one passkey marker remained rooted through `sun.misc.Cleaner` / `CharsetEncoderICU.allocatedInput` is withdrawn. The original output remains preserved in the restricted capture directory.

The corrected inspector skips a field only when it is named `referent` and declared by `java.lang.ref.Reference`. It reanalyzed all 16 retained API 35 HPROFs; no captures or candidate APKs were changed.

## Corrected results

All 16 analyses completed with no nonempty error output. The positive-control marker remained strongly reachable in every capture. Counts are marker slots with at least one strongly reachable match divided by target slots.

| Cohort | Baseline | Active | Derivation | Disposed | Terminal |
|---|---:|---:|---:|---:|---:|
| Mnemonic/recovery (4 slots) | 0/4 | 3/4 | 0/4 | 0/4 | 0/4 |
| Passkey identity (5 slots) | 0/5 | 5/5 | — | — | 0/5 |
| Vault note (7 slots) | 0/7 | 7/7 | — | 0/7 | 0/7 |
| Vault password/card (21 slots) | 0/21 | 21/21 | — | 0/21 | 0/21 |

Exact marker matches may remain in unrooted objects; their origin and lifetime are unknown. These captures establish only Java heap strong reachability at the observation checkpoints for synthetic test data. They do not prove zeroization, complete heap absence, native/provider/database/page-cache behavior, or physical erasure.

## Integrity and access

The existing 16-entry raw HPROF manifest is unchanged: SHA-256 `315854b38be3e4cf8de198ef853e06350130597e9fbabfd9304deca45649be14`. The new 52-entry `D:\SEC065-heap-t168-api35-0fef38a\t168-api35-reference-aware-analysis-SHA256SUMS.txt` binds all 16 HPROFs, four expected-marker dictionaries, 16 corrected analysis outputs, and 16 corresponding error files. It has zero digest mismatches and SHA-256 `b255a9452ee69797bff3af3ce8fe3afb3365065bee0f0e0030769c49045a29d5`. A recursive ACL audit covered 88 filesystem objects; the root has inheritance disabled and no unexpected allow ACEs were found (only current operator and SYSTEM are allowed).

## Reviewer action and limits

Please reassess the passkey identity owner using the corrected analysis and record whether the withdrawn rooted-path claim changes any candidate-specific row disposition. The original reviewer response and **Do not approve** disposition remain unchanged. Keep the synthetic fixture, debug-enabled emulator, unknown-origin unrooted matches, and production/native/provider/database/platform limitations explicit; this correction does not close T168.

The API 29 correction for the same candidate is in `t168-candidate-0fef38a-reference-aware-heap-correction-20261201.md`.
