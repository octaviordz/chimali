# R5-F01 disposition addendum

Disposition: **Accepted with limitations — documented verifier-preservation exception**.

The reviewer confirmed that the prior verifier bytes are unavailable to them and were not retained in the available reviewer artifacts. The original verifier’s modification date, reason and author remain unverified. The old expected verifier digest (`18b641fd1c7f669c9ce124a42c1a34ee6caeaa80ec907f1b0a4dd76d05e1f576`) and current verifier digest (`d45e5c2fad5a59c4c8e5983e93895b2f833e75bcccb3d0272ca1687db7026388`) are both preserved unchanged. The original manifest digest (`bd06735046d720796e33393dfd047af65aabc7304f387f40002517a40c67cb90`) and its 14 evidence payloads remain verified.

The earlier `original_packet_modified=false` in `preservation_evidence.txt` describes only that the follow-up activity left the current evidence directory untouched. It does **not** mean the directory is historically byte-identical to the originally reviewed packet. The verifier discrepancy is genuine and remains disclosed. The fail-closed regression tests passed 4/4, and the mismatched verifier was not invoked.

The reviewer accepts the preservation exception for this bounded metadata/evidence-integrity assessment. The earlier trace-disabled assumption skip classification and runtime accounting do not change. This disposition does not recover the old verifier or establish when, why or by whom it changed.
