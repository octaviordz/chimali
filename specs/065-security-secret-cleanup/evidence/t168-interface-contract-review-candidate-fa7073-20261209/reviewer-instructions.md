# Independent Reviewer Instructions

1. Verify `SHA256SUMS.txt` and run `python -B verify.py`. Report any mismatch before reviewing.
2. Confirm the candidate commit/tree and capture ID in `binding.json`, `evidence/capture-manifest.json`, and the comparison decision. This packet is candidate-specific to `fa7073bc`; the older `9972d843` and `43aa3a9` dispositions do not independently review this tree.
3. Review the six rows in `reassessment-template.csv`. For each, determine whether the assertion is supported by the included declarations, implementation paths, tests, and exact candidate evidence. Scope the conclusion to the behavior and runtime actually exercised. The two seed APIs have one production implementation in the included Android source sets. The clipboard DI supplement shows only the application binding on one API 35 ATD; it is not clipboard lifecycle evidence.
4. Review every entry in `carry-forward-main-template.csv` and `carry-forward-removals-template.csv`. The predecessor decisions are context only. Explicitly record `Accept carry-forward` or `Reject carry-forward` and rationale for every row. Preserve unresolved limitations when accepting a prior unresolved result.
5. Record the six focused row dispositions and rationale in the blank reviewer fields. Do not infer production R8/signing, heap/device/native/provider/platform/storage erasure, integration, publication, or release acceptance from these reports or this transformed-target comparison.
6. Return the completed CSVs and a candidate-specific disposition/findings record in a separate sibling directory. Leave this packet and its templates unchanged.

Suggested focused dispositions: `Accepted with limitations` or `Unresolved`. Any other disposition should include its definition and evidence.
