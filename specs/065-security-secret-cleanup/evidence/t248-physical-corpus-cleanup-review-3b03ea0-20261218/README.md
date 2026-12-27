# T248 physical-corpus setup-failure cleanup review

## Candidate binding

- Candidate commit: `3b03ea064874a7590ebf4e3e474d19a0d5812d4a`
- Candidate tree: `585385ab35d5a3371c98e9221d5c67c690112c8c`
- Parent: `8c8dddd564f032ef61031989234a6e0c58d6c09c`
- Register row: T188 `USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001`
- Original rejected candidate: R6 `a221f970f60c568bbf46b35ce3bb38351773e84f`

This packet requests a candidate-specific reassessment of the R6 rejected row. It preserves the R6 disposition and the prior `71b9599` packet; no prior response or ledger is overwritten.

## Change and evidence

`PhysicalCorpusVectors` is now a shared test fixture used by the physical BLE client and by a host cleanup test. The new host test retains references to all six exact arrays from the fixture, injects a setup/permission-adoption failure through `withOwnedResource`, verifies the action is not entered, and verifies every retained original array is zeroed. Existing cases retain the setup-release-failure cleanup assertion. `reset()` supplies fresh singleton arrays for later device-test use, avoiding test-order dependence after a cleanup test clears them.

Candidate-bound clean-checkout host report: `reports/TEST-OwnedResourceCleanupTest.xml` — 3 tests, 0 failures, 0 errors, 0 skips. `clean-checkout-host-test-gradle.txt` records the forced rerun. `clean-checkout-compile-style-detekt-gradle.txt` records successful Android device-test compilation, host/device ktlint checks and Detekt. The repository commit hook also completed the full local CI sequence successfully, including Ktlint, Detekt, release lint, manifest/security-policy checks, compile-all and Android host tests.

The clean checkout was at the exact candidate commit and had no worktree changes. No Android device, physical BLE peer or corpus execution was used for this host assertion. The earlier dirty-worktree attempt is not used as the primary evidence.

## Review limits

Assess only the named T188 row and this exact candidate. The host assertion covers the synthetic setup-failure cleanup path and exact original array references. It does not exercise Android permission APIs, BLE/GATT callbacks, physical corpus transport, native/provider/OS copies, production R8/signing, hosted integration, release readiness or overall T181/T188 closure. T248 remains open until the response is independently verified and task criteria are reconciled.

## Files

- `sources/`: four candidate-bound source snapshots.
- `source-bindings.csv`: repository paths, Git blob IDs and SHA-256 values.
- `candidate-change.patch`: exact commit patch.
- `prior-r6-t248-response.csv`: preserved prior T188 rejection row for comparison.
- `reports/`: exact-candidate focused JUnit XML.
- `clean-checkout-*.txt`: clean-checkout test and compile/style/detekt transcripts.
- `candidate.txt` and `workspace-state.txt`: identity and run-state records.
- `review-response-template.csv` and `reviewer-instructions.md`: return materials.
- `verify_packet.py`: validates manifest, candidate bindings, XML outcome and response-template schema.

No conclusion is supplied on whether the remediation is adequate; that decision is requested from the independent reviewer.
