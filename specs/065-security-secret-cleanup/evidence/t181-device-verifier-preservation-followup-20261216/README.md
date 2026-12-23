# T181 R5-F01 verifier-preservation follow-up

## Status: unresolved

This versioned supplement records the R5-F01 evidence-preservation discrepancy without modifying the original device-test evidence directory. The currently observed verifier is preserved byte-for-byte as `preserved-current-verifier-d45e5c2f.py`; the original `SHA256SUMS.txt` is copied as `preserved-original-manifest.txt`.

The reviewer-provided pins are:

- Previously reviewed original verifier SHA-256: `18b641fd1c7f669c9ce124a42c1a34ee6caeaa80ec907f1b0a4dd76d05e1f576`.
- Current verifier SHA-256: `d45e5c2fad5a59c4c8e5983e93895b2f833e75bcccb3d0272ca1687db7026388`.
- Original evidence manifest SHA-256: `bd06735046d720796e33393dfd047af65aabc7304f387f40002517a40c67cb90`.

The preserved current verifier and original manifest match the current evidence directory. The current verifier does not match the earlier reviewer-pinned verifier. The earlier verifier bytes were not found in this checkout, the other enumerated Chimali worktrees, the 20 `verify_packet.py` files found under `D:\temp`, or the targeted T181/R5 transfer archives. The evidence directory is untracked in Git, so Git history here cannot explain when or why the file changed. This bounded search does not prove that no authentic copy exists elsewhere.

`verify_preservation.py` checks the independently pinned verifier digest and manifest digest before it can invoke the original verifier. In the present state it intentionally refuses invocation and reports the mismatch. The regression tests cover a changed verifier, a changed manifest, a clean matching pair and the observed current mismatch. A successful run of this supplement means the mismatch was reproduced fail-closed; it does not mean the original verifier was restored or R5-01 accepted.

The reviewer must provide the authentic verifier bytes matching the earlier pinned digest, preferably with the original sealed archive, or explicitly reassess a documented preservation exception and superseding packet. Do not replace the expected old digest with the current one. No new Android run is needed for this integrity issue.
