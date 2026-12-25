# Independent reviewer instructions

Review the four T181 rows in `t181-row-context-r4.csv` at candidate `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`. This is an exact-candidate host-evidence supplement. Do not transfer T188, T207 or another candidate’s dispositions.

1. Verify `SHA256SUMS.txt`, ZIP CRC, and run `verify_packet.py --repository <checkout>`.
2. Confirm reviewer eligibility and disclose prior participation. Return a separate disposition, rationale and limitations for each row.
3. For `U-FIDO-CTAP-RESPONSE-BUILDER-OWNER-001`, inspect the success/failure cleanup assertions for serialized authenticator-data and status payload. Distinguish these buffers from borrowed input arrays and caller-owned HID reports after return.
4. For `U-FIDO-TEST-CREDENTIAL-ID-BUFFER-CLEANUP-001`, inspect success and exception-path assertions that the original synthetic label and credential buffers are zeroed; immutable returned fixture IDs intentionally survive.
5. For `U-FIDO-LOG-DIRECTORY-CONTRACT-OWNER-001`, assess the writer tests as evidence for the common provider contract. The injected test provider and host filesystem do not establish Android’s real destination, OS/storage behavior, or all application sinks.
6. For `U-FIDO-MLDSA-CROSS-ENGINE-RESOURCE-001`, check that the host test consumes the packaged fixture and clears decoded mutable arrays. Immutable JSON/parser strings and provider key objects remain outside explicit erasure evidence.
7. The schema audit-time test is retained under `reports-excluded/` for complete run accounting but is intentionally not evidence for the schema deletion/secret-row cleanup claim.
8. Return reviewer identity/role/date, candidate/tree, one disposition and rationale per ID, accepted limitations, and a SHA-256 manifest. Preserve existing R4/R10/R12/R13 ledgers until the response is verified.

This packet does not authorize task closure or production, release, hosted-integration, publication or promotion acceptance.
