# Independent reviewer instructions

Review candidate `3b03ea064874a7590ebf4e3e474d19a0d5812d4a` / tree `585385ab35d5a3371c98e9221d5c67c690112c8c` for T188 row `USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001` only.

1. Verify the ZIP SHA-256, ZIP CRC and every entry in `SHA256SUMS.txt`. Run `python verify_packet.py --repository <clean checkout of this repository>`.
2. Confirm reviewer independence from implementation and test authors. Disclose prior review participation and any actual conflict; prior participation alone is not disqualifying under the owner's current rule.
3. Verify the four source snapshots against their exact Git blobs in the candidate. Inspect the full acquisition/setup/release/action/clear ordering in `FidoBlePhysicalCorpusClientDeviceTest.kt` and `OwnedResourceCleanup.kt`.
4. Assess whether the new test establishes zeroing of each of the six original `PhysicalCorpusVectors` array references when setup (the permission-adoption step in production use) fails; whether setup release is still attempted; whether action is skipped; and whether cleanup still runs when release fails. Inspect the exact JUnit XML and transcripts.
5. Decide whether moving the shared fixture, its reset behavior, and the file-scoped `MagicNumber` suppression are appropriate. The suppression is limited to protocol-byte fixture data.
6. Return the completed one-row CSV with disposition, candidate-specific rationale, limitations, missing evidence, reviewer identity/role/date, and independence statement. Include a signed or attributable review note and SHA-256 manifest for all returned files.

Keep the prior R6 rejection unchanged. Do not transfer a disposition to another candidate, T181, another T188 row, or broader release/integration decisions. The packet contains no physical BLE peer or corpus run.
