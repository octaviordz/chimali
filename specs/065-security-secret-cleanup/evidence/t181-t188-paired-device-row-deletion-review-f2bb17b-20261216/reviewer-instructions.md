# Reviewer instructions

1. Verify the packet SHA-256 manifest and run `python verify_packet.py`.
2. Confirm exact candidate commit/tree, source bindings and one-pass JUnit result.
3. Review the SQL schema, repository deletion method and test assertions. Assess whether these directly answer the paired-device cleanup row.
4. State clearly whether your disposition covers only targeted logical row deletion; migration-path and physical SQLite/WAL/media erasure are not tested.
5. Complete the response CSV with reviewer identity, independence from the T188 response author and implementation author, disposition, rationale, evidence and limitations. Do not infer broader task closure or product/release acceptance.
