# T206 / R5 candidate follow-up review — a221f970

## Candidate binding

- Commit: `a221f970f60c568bbf46b35ce3bb38351773e84f`
- Tree: `0b3ef4530e17c46d3f169801951a92052416a578`
- Parent: `6b84792d150470e1c774aa61ccbe3570ec8ad4b5` (the previously packeted R5 candidate `6b84792d150470e1c774aa61ccbe3570ec8ad4b5`)
- Branch: `codex/r5-fido-cleanup-followup`
- Review scope: three rows in `reviewer-response-template.csv`. This is a successor packet; the sealed 6b84792 packet and all prior reviewer responses remain unchanged.

The two test-only changes in this commit replace exception-throw idioms that failed Detekt; they preserve the prior test assertions. The commit also contains a minified clipboard lifecycle instrumentation test and its test manifest that were present in this working tree. Those app files are disclosed as additional candidate content and are not evidence for the three R5 FIDO rows.

## Evidence

- Candidate source snapshots are checked byte-for-byte against Git blobs for the exact commit by `verify_candidate.ps1`.
- Host JUnit XML: `PostQuantumCryptoTest` 15 tests / 0 failures, errors or skips; `OwnedByteArrayCleanupTest` 1 / 0; `FidoBleLifecycleTest` 18 / 0. These retained reports were generated in the dirty working tree immediately before commit; the exact tested source files match this commit's Git blobs. Do not interpret this as a clean-checkout execution.
- `local-ci-no-fix-final.log` records the full no-fix local CI run: Ktlint, Detekt, Release lint, manifest checks, compile-all, unit tests and KMP Android host tests passed. It ran before commit in the same dirty checkout; its candidate source files were subsequently committed unchanged as `a221f970f60c568bbf46b35ce3bb38351773e84f`. The normal pre-commit hook reran the pipeline after commit and passed. No hosted integration, publication, or clean-checkout claim is made.
- The failed task-name probe for the new app instrumentation source is not represented as a test failure: `:app:compileAndroidTestClipboardAuditMinifiedKotlin` does not exist, and Gradle task listing is currently blocked by an unrelated Compose Preview configuration error (unit tests disabled for the debug variant). No device run of that app test was performed.

## Limits preserved

No physical BLE corpus/reconnect test was run and no authenticated BLE/FIDO peer was available. Host results do not establish Android Bluetooth stack behavior, successful PrivateKey destruction, provider/native/OS memory erasure, physical/OEM behavior, production R8/signing, hosted integration, publication, promotion, release acceptance or task closure. The exact candidate's comparison status remains comparison-only as previously recorded.

## Integrity

Verify this folder's `SHA256SUMS.txt` before use. The external ZIP and sidecar digest are generated alongside this directory. The checksum manifest covers every regular file in the directory except itself.
