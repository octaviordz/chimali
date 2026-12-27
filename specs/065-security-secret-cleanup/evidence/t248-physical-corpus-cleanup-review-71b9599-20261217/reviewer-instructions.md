# Independent reviewer instructions

Please review candidate `71b95998651ddc4c005c839342e735689aaccb6b` (tree `2f1e1f532a22c2f2e11b4c48d52c6822ac623056`) for the single T188 row `USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001`.

1. Verify this packet's SHA-256 manifest and archive hash/CRC. Run `verify_candidate.ps1` from the repository root. Confirm the candidate commit/tree and that all three included source files are byte-identical to those in the candidate.
2. Confirm your independence from the remediation and test authors. Prior R5/R6 participation is disclosed and is not disqualifying under the owner's revised eligibility rule; disclose it and any actual conflict.
3. Inspect the whole resource lifetime in `FidoBlePhysicalCorpusClientDeviceTest.kt` and `OwnedResourceCleanup.kt`, especially the ordering of vector acquisition, permission adoption, teardown, and clearing when setup/release/action throws.
4. Inspect both focused tests and the included JUnit XML. Decide whether all six *original* array references are shown cleared after setup failure, whether cleanup is attempted when release fails, and whether primary/cleanup exception handling is adequate.
5. Return one row in `review-response-template.csv` with a disposition, candidate-specific rationale, limitations and any remaining evidence. Add a signed/reviewed disposition note and SHA-256 sums for all returned files.

Keep your decision limited to this candidate and row. Do not close T248, change the historical R6 response, or infer task closure, release/production acceptance, hosted integration, publication or promotion. No physical BLE peer run is included.
