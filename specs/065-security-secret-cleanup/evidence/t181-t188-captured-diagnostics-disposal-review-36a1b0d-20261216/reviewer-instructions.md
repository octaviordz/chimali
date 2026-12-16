# Reviewer instructions

1. Verify `SHA256SUMS.txt` and run `python verify_packet.py`.
2. Confirm commit/tree in `candidate-and-run.txt`, source copy hashes, and the one-pass JUnit report.
3. Inspect `CapturedDiagnostics.kt` and `CapturedDiagnosticsOwnershipTest.kt`. Decide whether capture then close-time list clearing and logger restoration sufficiently support the narrow test-helper ownership claim.
4. Keep in-memory immutable-string bytes, outside copies, application runtime logging, heap/OS/provider, and release behavior explicitly outside this test's claim.
5. Complete `review-response-template.csv` with identity, independence from the original T188 reviewer and this implementation, disposition, rationale, evidence and limitations. Do not infer task closure, release, production, hosted integration, publication or promotion acceptance.
