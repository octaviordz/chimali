# T168 Candidate Heap Review Addendum — `0fef38a`

This addendum supplies candidate-bound physical heap evidence for independent reassessment. It supplements the completed review without changing its original CSV or disposition.

- Candidate commit/tree: `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`
- Device: Xiaomi Mi A2, Android 10 / API 29
- Candidate instrumentation: four synthetic `LeakCanaryMnemonicOwnerTest` methods, each `OK (1 test)`; 16 stage dumps inspected with `HeapMarkerInspector`
- Sanitized result: [`t168-candidate-heap-mi-a2-api29-20261130.md`](t168-candidate-heap-mi-a2-api29-20261130.md), SHA-256 `278b28c8a333e73bfc6c10cdf06041e8250d58cc58b6e2a2b1f6f3701af732a7`
- Raw HPROFs and synthetic marker dictionaries: `D:\SEC065-heap-t168-0fef38a`, outside Git, ACL protected (58 entries verified; only current operator and SYSTEM; no inherited permissions)
- Restricted raw HPROF SHA-256 manifest digest: `293df3a5a4b03666f477bf57992c2ebab17160f71d4ff5a8f0ab7c4ca6700303`

## Review requests

1. Reassess heap assertions for `U-APP-HEAP-AUDIT-VARIANT-001` and `U-APP-MNEMONIC-LEAK-TEST-001`; identify any additional owner rows supported by these exact tests.
2. Accept or challenge the zero-rooted disposed/terminal observations for vault note, password/card, and passkey identity fixtures. They establish only no rooted exact-marker match in the captured Java heap at those checkpoints, not byte erasure or absence from native/provider storage.
3. Explicitly disposition the mnemonic marker that remains rooted through JDK Cleaner / Android KeyStore operation output in disposed and terminal dumps. Its exact origin and lifetime are unresolved; preserve as provider-bound Unresolved unless evidence supports a narrower conclusion.
4. Keep API 29, debug-enabled heapAudit signing, synthetic fixtures, and untested Android/OEM/provider/native/database paths as explicit limitations. The raw heap directory is restricted; arrange reviewer access through the owner’s controlled channel if not available in the local environment.

The candidate review remains **Do not approve** until the reviewer records any revised row dispositions and unresolved limitations in a separate supplement with new hashes. Do not modify the previous reviewer response or this candidate’s source identity.


