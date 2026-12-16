# Independent reviewer instructions — CTAP reset and credential result ownership

Review only the two IDs in `review-rows.csv` for the exact candidate/tree in `candidate-and-run.txt`.

1. Verify `SHA256SUMS.txt`; run `python verify_packet.py --repository <candidate-checkout>` to check exact tree, source blobs, two reports, and row IDs.
2. State reviewer identity/role and whether you authored the original T188 response or these changes. Disclose cross-session authorship uncertainty; do not claim independence unless eligible.
3. For `USAGE-U-FIDO-RESET-HANDLER-OWNER-001`, assess the 2-test host report and the explicit limit that the handler is not wired to production CTAPHID routing and lacks required user-presence/power-up-window checks. Do not treat host mapping as a live ceremony.
4. For `USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001`, assess the 1-test report verifying both erase methods clear mutable attestation and credential owners. State what caller/platform/heap behavior this does not prove.
5. Complete both rows with separate T181 and T188 dispositions/rationales, preserving IDs and column order. Return the response, review rationale, identity/independence statement, and SHA-256 manifest. Do not infer task closure, production/release acceptance, hosted integration, publication, or promotion.
