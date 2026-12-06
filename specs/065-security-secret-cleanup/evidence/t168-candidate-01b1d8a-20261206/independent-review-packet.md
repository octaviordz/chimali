# Independent security review packet — candidate 01b1d8a

## Review request

Independently reassess the exact candidate, source inventory, all 348 rows in `t168-independent-review-response-template.csv`, the prior review concerns, and only the evidence included here. Fill every reviewer-owned field or leave the row unresolved with a specific rationale. This packet is not integration or release approval. The earlier review of candidate `2cf0a99`, candidate `9321715`, and any other candidate does not transfer dispositions or runtime/heap results to this candidate.

## Bound identities

- Candidate commit/tree: `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca` / `5e9342d1a4030efc643a985853cf1d85e5bce902`
- Candidate capture: `ed64c21a-7130-4c12-af91-1b949e1b8076`; API 35 AOSP ATD, Android 15, `emulator-5554`
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`
- Original protected target: `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- Published transformed comparison target: `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`, AGP `9.5.1`
- Accepted target run: `5826020c-430c-4dc2-82cd-3bee8014a5ae`; its published read-back, accepted index, and refresh-acceptance record are included under `published-target-readback/`.

## Capture and canonical comparison

The exact candidate capture completed with 304 suites / 1,944 test cases: 1,940 passed, 4 skipped, no failures or errors. Repository coverage is 106,996 / 156,591 instructions (68.328%); configured floors passed. The trusted canonical comparison reports `TransformedTargetComparisonOnly`, compatibility `Compatible`, regression `Passed`, comparison `Passed`, and no unmet reasons. `promotion_eligible=false`, publication remains `Pending`, and integration remains `Unverified`. The comparison is not an ordinary integration promotion or release approval.

The first verifier invocation omitted the explicit transformed-target comparison-only switch and failed closed. Its immutable failure record is included in `canonical-comparison-initial-missing-mode/`. The passing decision in `canonical-comparison/` is from the corrected invocation with the required switch. This invocation detail does not change the capture or the corrected decision.

The capture emitted a cleanup warning: `run-as: unknown package: com.chimali.fido2.test` while attempting to remove a temporary Android test-filter file. Removal was not confirmed.

The run includes a candidate-bound `:core:bluetooth` removal proof bound to the exact original target, transformed tested target, published target inventory/counters, and candidate trees. The trusted comparison verifier accepted the proof, preserves target counts, and evaluates the candidate aggregate from its remaining modules. Do not infer a product-security disposition for Bluetooth from the coverage treatment.

## Vault dismissal regression

`VaultDetailOwnershipTest.xml` is the exact-candidate test report (SHA-256 recorded in `test-report-attribution-audit.json`). It reports 12 tests passed with no failures, errors, or skips. The new parameterized regression `dismissalDuringLabelLookupSkipsDecryptionAndErasesFetchedItem` covers PASSWORD, CREDIT_CARD, and NOTE; it verifies that dismissal during the label lookup prevents decryption and clears the fetched title, payload, and CRDT buffers. This is a host unit-test result, not proof of complete runtime heap or provider erasure.

## Vault deletion heap cohort clarification

For reassessment of `U-VAULT-ITEM-MUTABLE-OWNER-001`, the exact-candidate `LeakCanaryMnemonicOwnerTest#vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` cohort constructs a Koin graph with `vaultModule` and `coreDataModule`, obtains `VaultService` from that graph, and exercises synthetic save, read, and delete operations against the isolated SQLDelight database. `VaultModule.kt` binds this service to `VaultRepositoryImpl`; this deletion cohort does not use the proxy `VaultService` used by separate vault-detail heap cohorts. After repository deletion, the test explicitly calls `clearMemory()` on the returned `VaultItem` before the deleted checkpoint and verifies the database row is gone. There is no `VaultService.clearMemory()` method; the mutable-buffer operation is `VaultItem.clearMemory()`.

This is a source-level clarification, not a new remediation or automatic row acceptance: the same test path is present in candidate `2cf0a99`, and this cohort does not itself exercise `VaultViewModel`'s deletion orchestration. Please reassess the prior finding against the exact source, test report, and heap cohort here, and state any remaining limitation explicitly.

## Evidence gaps and scope limits

Candidate-specific synthetic heap cohorts for `01b1d8a` are included under `heap-api29-api35-20261206/`: ten passing `heapAudit` runs across five lifecycle cohorts on physical API 29 and API 35 ATD, with 40 HPROFs analyzed. The evidence supports only that tested markers were not reachable from the inspector's enumerated strong GC roots at disposal/deletion and terminal checkpoints; unrooted matches remain with unknown origin. Candidate-specific synthetic clipboard observations are included under `clipboard-api29-api35-20261206/`: scheduled cleanup was observed and the marker was absent on both devices; after ordinary process termination the marker remained after 30 seconds; after force-stop it remained with no terminal app cleanup receipt and the outcome is `Unverified`. The independent observer performed ownership-checked cleanup after termination and verified absence. Do not transfer candidate `2cf0a99`, `9321715`, or `2553af2` clipboard/heap dispositions. Rows requiring other evidence remain unresolved or must be narrowly dispositioned using exact-candidate evidence. Production signing/R8, live HID ceremony, OEM/runtime destinations beyond these two environments, hosted integration, native/provider/database/page-cache behavior, zeroization, and physical-media erasure are not established.

Review all prior concern areas against this exact tree: clipboard assertions and post-termination behavior; exceptional/cancellation cleanup; Bluetooth exception handling and removed-module treatment; test-report attribution; inventory rationale accuracy; HMAC/credential-signing behavior; vault deletion and owner lifecycle; and the new stale-detail dismissal race. The reviewer owns row dispositions and overall review status.

## Packet contents

- `candidate-run/`: complete sealed exact-candidate coverage capture, manifest, counters, inventory, source reports, and removed-module proof.
- `canonical-comparison/`: corrected transformed-target comparison decision and report.
- `canonical-comparison-initial-missing-mode/`: preserved failed decision from the first invocation, which omitted the required explicit comparison-only switch.
- `published-target-readback/`: target run read-back, publication receipt, accepted baseline index, and refresh-acceptance record.
- `t168-candidate-source-inventory-01b1d8a.json`: 731 source-file hashes and 637 usage rows refreshed to this exact commit/tree.
- `t168-independent-review-response-template.csv`: 348 rows; all reviewer-owned fields are blank.
- `VaultDetailOwnershipTest.xml`: exact-candidate focused suite report.
- `heap-api29-api35-20261206/`: sanitized exact-candidate heap analysis, cohort summary, and digest-bound manifest. Raw HPROFs, marker dictionaries, and instrumentation transcripts are retained outside Git under the restricted directory recorded in the manifest.
- `clipboard-api29-api35-20261206/`: six sanitized exact-candidate clipboard observations and digest-bound manifest. Raw controller outputs remain outside Git under the restricted directory recorded in the manifest.
- `candidate-source-delta.md`, `crosswalk-summary.json`, `inventory-refresh-summary.json`, and `test-report-attribution-audit.json`: source and test provenance summaries.
- `verify-packet.py` and `verify-candidate-source-inventory.py`: fail-closed packet and source-identity checks.
- `SHA256SUMS.txt`: SHA-256 hashes for all packet files other than the checksum file itself.

Return the completed CSV, an independent disposition, findings, and final hashes in a separate sibling folder named `t168-independent-review-response-01b1d8a-YYYYMMDD/`. Do not change this packet or its blank template. T168 remains open.
