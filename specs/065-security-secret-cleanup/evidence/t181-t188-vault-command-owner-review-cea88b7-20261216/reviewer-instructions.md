# Reviewer instructions

Please independently review this packet for `USAGE-U-VAULT-COMMAND-OWNER-001`.

1. Verify `SHA256SUMS.txt` and run `python verify_packet.py`. If you have the repository checkout, also run `python verify_packet.py --repository <checkout>` to confirm the included production/test source copies match candidate commit `cea88b7d12bcecf3305f7016bfdaa9ca1c898416`.
2. Confirm whether the three test cases directly establish cleanup for Create, Update (populated and absent buffers), and Delete. Inspect the production implementation and consider whether the test scope matches the stated row.
3. Decide whether the test supports only the local `VaultCommand.clearSensitiveMemory()` owner contract or also supports any broader call-site/lifecycle claim. Keep broader claims unresolved unless separately evidenced.
4. Complete `review-rows.csv`, preserving the packet-owned columns and row ID. Enter `Accepted with limitations`, `Unresolved`, or `Rejected` in `reviewer_disposition`, and provide a specific rationale and limitations.
5. Identify yourself, role, review date, and confirm whether you authored the original T188 response or T189 implementation. If you cannot attest independence, label the response supplemental and do not use it to satisfy the independent-review gate.
6. Return the completed CSV, a concise disposition note, and a SHA-256 manifest covering the returned files. Do not edit the sealed packet files.

This review does not grant release, production, publication, hosted-integration, or task-closure acceptance.
