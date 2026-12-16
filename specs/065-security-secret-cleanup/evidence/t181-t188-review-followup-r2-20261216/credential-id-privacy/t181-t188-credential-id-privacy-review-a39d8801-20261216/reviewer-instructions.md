# Reviewer instructions

1. Verify every file in `SHA256SUMS.txt`, then run `python verify_packet.py`.
2. Confirm the packet binds to commit `a39d8801a4a947277fe72111ef246bc8e339125e` and tree `45e3ce4f56309c2d034d994d079192893c095051`.
3. Read the three bound source files and the exact JUnit XML. Confirm the two tests and their assertions.
4. Assess row `USAGE-U-CORE-CREDENTIAL-ID-HEX-001`: do the tests support the narrow claim that diagnostic string/error representations avoid revealing encoded or raw-hex credential identifiers? Consider separately the intentional `getIdBase64Url()` protocol accessor and its lifetime.
5. Return a completed `review-response-template.csv` with reviewer identity, independence statement, disposition, rationale, evidence references, and explicit limits. State whether you authored neither the T188 response nor this implementation. Do not infer broader task, release, production, hosted-integration, publication, or promotion acceptance.
