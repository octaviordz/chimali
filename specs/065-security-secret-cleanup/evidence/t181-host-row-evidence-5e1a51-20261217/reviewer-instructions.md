# Independent reviewer instructions — T181 host evidence at current candidate

Review only the eight T181 rows in `t181-current-row-context-r4.csv` at candidate `5e1a51dcc3f596cfb893f6177d5b914079ed129f` / tree `74bd66f8195204095968b0484127be29b6643e24`. This is a new current-candidate host run; it does not replace the historical c90 results or transfer any T188 decision.

1. Verify `SHA256SUMS.txt` and run `verify_packet.py --repository <checkout>`.
2. Confirm independence and disclose any prior participation for each row.
3. Inspect each row's exact owner-source/test-source blobs, the row/report crosswalk, retained XML and complete console transcript. Decide separately whether the test exercises the mapped claim; do not rely on aggregate test counts alone.
   For `U-FIDO-USER-CONSENT-REPOSITORY-API-001`, the retained report is for `UserConsentRepositoryImplTest` (the implementation suite), while the mapped row names the repository API. State explicitly whether this implementation-level evidence supports the API-owner claim or leaves an interface-level gap.
4. Return one decision per row (`Accepted with limitations`, `Unresolved`, or `Rejected`) with rationale and limits. Keep host-only behavior distinct from device, BLE, iOS, provider/OS/IME, heap, release/R8 and physical-erasure claims.
5. Return reviewer identity, role, date, independence statement and SHA-256 manifest. Preserve the existing R4 and historical ledgers until response integrity and exact candidate bindings are verified.

This packet does not authorize T181/T188 closure or release/production acceptance.
