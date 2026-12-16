# Independent reviewer instructions

Please assess only `USAGE-U-FIDO-PASSKEY-STORAGE-ERROR-001` for the exact candidate/tree in `candidate-and-run.txt`.

1. Verify `SHA256SUMS.txt`; run `python verify_packet.py --repository <candidate-checkout>` to check tree and committed source bindings.
2. State reviewer identity/role and whether you authored the original T188 response or these changes. Disclose cross-session authorship uncertainty; do not claim independence if the gate is not met.
3. Complete the row in `review-response-template.csv` with separate T181 and T188 decisions, rationale, and limits. Preserve ID and column order.
4. The direct helper test proves exception sanitization and cancellation propagation at `captureStorageResult`; the included repository sources show call sites but are not themselves executed by this failure assertion. Decide whether this is enough for the row or whether another direct repository-bound test is required.
5. Return the completed response, written rationale, reviewer identity/independence statement, and SHA-256 manifest. Do not infer task closure, production/release acceptance, hosted integration, publication or promotion from this packet.
