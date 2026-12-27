# Independent reviewer instructions

1. Verify this packet's `SHA256SUMS.txt` and the outer ZIP digest supplied with the handoff. Preserve the packet unchanged.
2. Confirm your reviewer identity, role, review date, and whether you authored any reviewed implementation or prior T188 decision. If your independence is uncertain, identify the response as supplemental.
3. Run `verify_packet.py` against the named repository checkout and run its five negative tests. Confirm the candidate commit and tree before reading the results.
4. Review all three untracked test sources and the 16 tracked source/build snapshots. The test APK includes the untracked paired-event and trace-sink cases plus the untracked credential-list render device test; do not describe the test source as committed to candidate `b557e3fb`.
5. Assess `U-FIDO-LOOKUP-TRACE-SINK-001` separately for T181 and T207. Inspect the allowed log schemas and paired segment cookies. Inspect `lookup-trace.pftrace` independently if you need to establish Perfetto async slices; the implementation agent has not decoded it.
6. Assess `U-FIDO-BT-TRANSPORT-PAIRED-EVENT-001` separately for T181 and T207. The test asserts successful `InteractionSuccessful` delivery and zero-filled retained RP/hash owners after handler completion. Decide whether those assertions establish the requested bounded cleanup path. Account for the synthetic host MAC and forced wrapper state: no physical host, BLE peer, or real pairing was used.
7. Return four distinct row dispositions, each with rationale, evidence references, candidate/tree binding, limitations, reviewer metadata and response SHA-256 manifest. Do not collapse the T181 and T207 decisions or infer a T188 decision.
8. Preserve all remaining limitations: API 35 emulator only, untracked test inputs, dirty checkout build, no decoded trace analysis by the implementation agent, no physical peer, no production/R8/signing, no heap/native/provider/OS erasure evidence, no process-death or failure-path cleanup evidence, and no release/integration/publication/promotion acceptance.

The packet requests bounded row reassessment only. It does not request or authorize task closure, publication, release or production acceptance.
