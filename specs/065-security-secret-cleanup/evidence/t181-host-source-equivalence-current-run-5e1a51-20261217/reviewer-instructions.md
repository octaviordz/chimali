# Independent reviewer instructions — T181 host evidence

Review three distinct T181 rows at `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`: `USAGE-U-FIDO-LEGACY-REPOSITORY-API-OWNER-001`, `U-FIDO-DB-SCHEMA-001`, and `USAGE-U-FIDO-LEGACY-SERVICE-API-OWNER-001`.

1. Verify `SHA256SUMS.txt` and run `python verify_packet.py --repository <Chimali checkout>`.
2. Inspect the complete `gradle-console.log`, `run-record.json`, three JUnit reports, all source bindings and tracked build-input bindings. Confirm the exact candidate, execution, reports and per-row limits.
3. Return a separate disposition/rationale for each row; address the database helper's lack of a production caller and the repository/service owner-transfer limits.
4. Preserve packet-owned fields and row order in `review-response-template.csv`; include reviewer identity/role/date, eligibility, prior participation, rationale and accepted limitations. Return a SHA-256 manifest.
5. Preserve the packet. Do not transfer T188 decisions or infer persistent-storage erasure, device/heap behavior, production/release, hosted integration, publication, promotion or T181 closure.
