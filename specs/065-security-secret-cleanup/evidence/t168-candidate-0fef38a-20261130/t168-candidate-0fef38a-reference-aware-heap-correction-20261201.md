# T168 Candidate `0fef38a` Reference-Aware Heap Correction

**Candidate:** `0fef38a219f01d17fe438899b45caf523c5b033f`  
**Candidate tree:** `eef13cad10e47524ed318f00be5c1036ead71a09`  
**Device:** Physical Xiaomi Mi A2, Android 10 / API 29  
**Corrected external analyzer source SHA-256:** `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`

## Correction to the original heap interpretation

The original `t168-candidate-heap-mi-a2-api29-20261130.md` analysis traversed every heap instance field as a strong reference. It followed `referent` fields declared by `java.lang.ref.Reference`, so its reported JDK Cleaner / Android Keystore path at mnemonic disposal and terminal checkpoints was not a strong path from a Java GC root. The original report's “provider retention” conclusion is withdrawn. Its raw HPROFs and original outputs are preserved; this supplement provides the corrected reanalysis without changing the candidate, captures, original reviewer response, or overall review disposition.

## Corrected reanalysis

All 16 retained HPROFs for candidate `0fef38a` were reanalyzed with the reference-aware inspector. The inspector excludes `referent` only when the field is declared by `java.lang.ref.Reference`. Each of 16 analyses completed with no nonempty error output, and the positive-control marker remained strongly reachable in all 16 captures.

| Cohort | Baseline | Active | Derivation | Disposed | Terminal |
|---|---:|---:|---:|---:|---:|
| Mnemonic/recovery (4 slots) | 0/4 | 3/4 | 0/4 | 0/4 | 0/4 |
| Passkey identity (5 slots) | 0/5 | 5/5 | — | — | 0/5 |
| Vault note (7 slots) | 0/7 | 7/7 | — | 0/7 | 0/7 |
| Vault password/card (21 slots) | 0/21 | 21/21 | — | 0/21 | 0/21 |

The result for the earlier mnemonic cohort therefore does not show a strongly rooted exact marker at disposal or terminal cleanup. Exact marker matches may remain in unrooted objects; their origin and lifetime are unknown. This is Java heap strong-reachability evidence at captured checkpoints only. It does not establish zeroization, complete heap absence, native/provider/database/page-cache behavior, or physical erasure.

## Integrity and access

The existing 16-entry raw-Hprof SHA-256 manifest is unchanged: SHA-256 `293df3a5a4b03666f477bf57992c2ebab17160f71d4ff5a8f0ab7c4ca6700303`. The new supplemental 52-entry `D:\SEC065-heap-t168-0fef38a\t168-mia2-reference-aware-analysis-SHA256SUMS.txt` binds the 16 HPROFs, four expected-marker dictionaries, 16 corrected analyzer outputs, and 16 corresponding error files. It has zero digest mismatches and SHA-256 `21cbfed7879daea5621ba8f0568c7a970c65cd4340109c71142a08915ccc82ac`. The recursive file ACL audit found zero unexpected allow ACEs; access remains restricted to the current operator and SYSTEM.

## Reviewer action and limits

Please disregard the original addendum's request to disposition a provider-retained mnemonic copy. If independently reviewing candidate `0fef38a`, reassess `U-APP-MNEMONIC-LEAK-TEST-001` using this corrected result and record whether it changes that candidate-specific row disposition. Keep the synthetic fixture, debug-enabled build, single physical API 29 device, unknown-origin unrooted matches, and production/native/provider/database/platform limitations explicit. The original reviewer response and **Do not approve** disposition are unchanged; this correction does not close T168.

The later candidate `15473c6` was independently reanalyzed across both API 29 and API 35 cohorts; see `../t168-candidate-15473c6-20261201/t168-reference-aware-heap-analysis-correction-20261201.md`.
