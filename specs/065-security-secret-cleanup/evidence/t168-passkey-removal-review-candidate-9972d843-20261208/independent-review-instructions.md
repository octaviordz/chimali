# Reviewer instructions

1. Verify `SHA256SUMS.txt` and run `verify-packet.py` from this directory.
2. Confirm candidate commit/tree, run ID, API 35 device, trusted harness identity, target refresh provenance and removal proof in `candidate-run/`, the target records, and `comparison/decision.json`.
3. Inspect `candidate-source-delta.patch` and every row in `removed-passkey-usage-review-template.csv` against exact candidate `9972d843a02d1f924519e8c8f5875feb67ea22d6`. Confirm the production-call and DI reachability claim and that the active FIDO2 implementation remains.
4. Record a reviewer disposition and rationale for each of the six removed usages. Separately state whether unaffected prior dispositions in `prior-review/` carry forward or need reassessment.
5. Preserve the limits: transformed-target-only comparison, no publication, hosted integration, production signing/R8, or release acceptance. T168 remains open.
6. Return the completed CSV and a concise reviewer disposition/findings addendum in a separate sibling directory. Do not modify this packet or its checksum manifest.
