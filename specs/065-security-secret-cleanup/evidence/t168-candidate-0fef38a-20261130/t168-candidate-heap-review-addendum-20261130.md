# T168 Candidate Heap Review Addendum — `0fef38a`

This addendum supplies candidate-bound physical heap evidence for independent reassessment. It supplements the completed review without changing its original CSV or disposition.

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`
- Device: Xiaomi Mi A2, Android 10 / API 29
- Candidate instrumentation: four synthetic `LeakCanaryMnemonicOwnerTest` methods, each `OK (1 test)`; all 16 stage dumps reanalyzed with a reference-aware inspector
- Sanitized result: [`t168-candidate-heap-mi-a2-api29-20261130.md`](t168-candidate-heap-mi-a2-api29-20261130.md), SHA-256 `c8b5d32d2634eb1dd520a5eec3a7369b447652872f5225da2dea6cb642b5ef43`
- Correction detail: [`t168-candidate-0fef38a-reference-aware-heap-correction-20261201.md`](t168-candidate-0fef38a-reference-aware-heap-correction-20261201.md), SHA-256 `72246a4f1625f62bab9f509fe0ba901391d4ab4e6c43e1e820f82e66d298354e`
- Raw HPROFs and synthetic marker dictionaries: `D:\SEC065-heap-t168-0fef38a`, outside Git, ACL protected (58 entries verified; only current operator and SYSTEM; no inherited permissions)
- Restricted raw HPROF SHA-256 manifest digest: `293df3a5a4b03666f477bf57992c2ebab17160f71d4ff5a8f0ab7c4ca6700303`; supplemental reference-aware analysis manifest: `D:\SEC065-heap-t168-0fef38a\t168-mia2-reference-aware-analysis-SHA256SUMS.txt` (52 entries; SHA-256 `21cbfed7879daea5621ba8f0568c7a970c65cd4340109c71142a08915ccc82ac`)

## Review requests

1. Reassess heap assertions for `U-APP-HEAP-AUDIT-VARIANT-001` and `U-APP-MNEMONIC-LEAK-TEST-001`; identify any additional owner rows supported by these exact tests.
2. Accept or challenge the zero-rooted disposed/terminal observations for vault note, password/card, and passkey identity fixtures. They establish only no rooted exact-marker match in the captured Java heap at those checkpoints, not byte erasure or absence from native/provider storage.
3. The originally reported mnemonic provider-retention path was a false positive because the inspector traversed `java.lang.ref.Reference.referent` as a strong edge. That interpretation is withdrawn; corrected analysis found 0/4 rooted mnemonic slots in disposed and terminal dumps. Please reassess the corrected result and record any revised candidate-specific disposition and limitations; unknown-origin unrooted matches remain.
4. Keep API 29, debug-enabled heapAudit signing, synthetic fixtures, and untested Android/OEM/provider/native/database paths as explicit limitations. The raw heap directory is restricted; arrange reviewer access through the owner’s controlled channel if not available in the local environment.

The candidate review remains **Do not approve** until the reviewer records any revised row dispositions and unresolved limitations in a separate supplement with new hashes. Do not modify the previous reviewer response or this candidate’s source identity.


