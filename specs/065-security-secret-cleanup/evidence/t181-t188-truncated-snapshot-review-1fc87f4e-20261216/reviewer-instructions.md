# Independent review instructions — truncated snapshot decoder cleanup

Review only `USAGE-U-FIDO-PASSKEY-SNAPSHOT-DECODE-OWNER-001` for the exact commit and tree in `candidate-and-run.txt`.

1. Verify `SHA256SUMS.txt` and run `python verify_packet.py --repository <candidate-checkout>`. Confirm candidate commit/tree and all three source blob bindings.
2. State your name/role and whether you authored the original T188 response or this implementation. Disclose cross-session authorship uncertainty; do not claim independence unless the project’s independence requirement is met.
3. Inspect the parser cleanup path and the test’s observation seam. The assertion captures the same `CharArray` reference after the synthetic `rpId` is extracted, then verifies it is zeroed after a later truncated field causes parsing to fail.
4. Assess whether this is sufficient for the T181 and T188 row. Keep the decision bounded: this test does not prove all parser failures, cancellation, serializer internals, provider/native/OS copies, database/WAL/media erasure, production R8/signing or platform behavior.
5. Fill the response template without changing the ID or column order. Return completed response, rationale, reviewer identity/independence statement and a SHA-256 manifest. Do not infer task closure, release/production acceptance, hosted integration, publication or promotion.
