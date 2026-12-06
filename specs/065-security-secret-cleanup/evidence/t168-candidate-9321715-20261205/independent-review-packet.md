# Independent security review packet — candidate 9321715

## Review request

Review the exact candidate `93217150a2639b59cfc425922eb9e28996c28bf0` / tree `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`, the 348-row response template, and the included exact-candidate capture/comparison evidence. Reassess prior concerns and all source rows against this tree. Fill every reviewer-owned field or leave the row unresolved with a specific rationale. This packet is not integration or release approval.

The earlier review of candidate `2cf0a99` is preserved separately (84 Accepted with limitations, 264 Unresolved, overall Pending). None of those dispositions or its clipboard/heap run evidence transfers automatically to this candidate.

## Exact candidate, capture, target, and harness

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Candidate capture: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`, API 35 AOSP ATD
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`
- Original protected target: `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- Published transformed comparison target: `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c`, AGP `9.5.1`
- Published target run: `5826020c-430c-4dc2-82cd-3bee8014a5ae`; archive/read-back evidence is included under `published-target-readback/`.

## Capture and comparison result

The exact candidate capture completed with 1,938 tests across 304 suites: 1,934 passed, 4 skipped, no failures/errors. Repository instruction coverage is 68.325%; applicable floors passed. The canonical comparison decision records `TransformedTargetComparisonOnly`, comparison Passed, compatibility Compatible, regression Passed, `promotion_eligible=false`, publication Pending, and integration Unverified. Do not interpret this result as hosted integration or release approval.

The capture records a post-workload cleanup warning (`run-as: unknown package: com.chimali.fido2.test`). Cleanup of that temporary filter file is not confirmed.

The new exact-candidate regression `VaultViewModelTest.successful delete erases and removes listed item when reload fails` is present and passes in the retained 20-case test class XML. It uses synthetic mutable title/payload/CRDT arrays, confirms a deleted item is immediately removed and zeroed when the follow-up reload fails, and does not establish heap/provider/native erasure.

## Candidate source delta and limits

See `candidate-source-delta.md` and `t168-candidate-source-inventory-9321715.json`. The source delta since candidate `2cf0a99` is limited to the ViewModel deleted-item cleanup and its test. The refreshed inventory has 731 files and 637 usage records; five proposal-versus-candidate rationale hash differences remain disclosed in `inventory-refresh-summary.json`.

Candidate-specific API 29 supplements include the physical Mi A2 heap and clipboard cohorts. The API 29 clipboard replacement run Passed only the safe-skip behavior: the target reported `SkippedOwnershipUnavailable` with verified timing, the observer independently found the synthetic replacement, and ownership-checked observer cleanup later verified absence. It does not establish automatic removal of replacement content. The API 35 heap supplement includes four successful synthetic cohorts on AOSP ATD: vault repository deletion, passkey identity disposal, vault-detail disposal, and password/card payload disposal (15 checkpoints total). The passkey cohort passed on its third attempt after two target-startup crashes; failed attempts are retained and excluded. The API 35 mnemonic disposal cohort remains incomplete after an initial crash and three retries (two partial timeouts and one pre-checkpoint process crash). Three earlier API 35 clipboard attempts failed before a valid target observation, and a focused observer probe crashed at startup. Subsequent exact-candidate runs measured scheduled cleanup (Passed with an independent absent observation), ordinary process termination (Observed with the marker still present after the scheduled deadline), force-stop (Unverified because no terminal cleanup outcome was observable, although the marker remained present), and two app-switch attempts (first Unverified; retry 2 Passed the safe-skip path, `SkippedOwnershipUnavailable`, while the observer found the marker and later verified ownership-checked cleanup). Three API 35 clipboard-replacement attempts are also retained: two old-controller receipts labeled Failed solely because no terminal target receipt arrived; those runs do not prove product cleanup failure. The corrected retry 3 is Unverified because no target terminal receipt or complete timing was observed; the observer confirmed the replacement remained and verified ownership-checked cleanup. The controller correction and synthetic regression test are included for review; per-run controller/classifier digests are in the evidence manifest. These API 35 results are synthetic on one AOSP ATD emulator. Force-stop, the first app-switch attempt, replacement cleanup, and other uncovered lifecycle cases remain Unverified. The JSON field `executionMode=physical-device` is a generic non-synthetic invocation label; the recorded API 35 fingerprint identifies an emulator. Candidate 2cf0a99 evidence remains separate and is not reused. Production signing/R8, hosted integration, live HID ceremony, other OEM/runtime destinations, and native/provider/storage/physical erasure are not established. Preserve these limits in row dispositions.

## Required reassessment

Review all 348 rows and the earlier concern areas: clipboard assertions and process termination, exceptional/cancellation cleanup, Bluetooth exception behavior and removed-module proof, report attribution, inventory rationale accuracy, HMAC/credential signing, and vault deletion.

For `U-VAULT-ITEM-MUTABLE-OWNER-001`, inspect the exact candidate source and distinguish `VaultItem.clearMemory()` from any `VaultService.clearMemory()` method (the latter does not exist on the interface). The author navigation note `t168-vault-owner-evidence-navigation-9321715.md` identifies the production Koin binding and makes explicit that the API 35 heap test manually clears the returned owner after production deletion; it does not claim the service clears caller-owned references. Also consider the ViewModel deletion/reload-failure regression and the repository owner-independence test, while retaining limits around all callers, heap roots, and runtime erasure. For `U-SEC-MASTER-SEED-PROVIDER-API-001`, see `t168-master-seed-provider-evidence-navigation-9321715.md` for exact interface/implementation/test/report hashes and the operation-level test map. It explicitly preserves the zero-suite inventory mapping, one-implementation host-test scope, partial API 29 heap result, and incomplete API 35 mnemonic cohort. Both notes are author-prepared navigation, not reviewer dispositions. Do not edit reviewer-owned fields yourself.

## Packet contents

- `candidate-run/1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d/`: full capture, counters, inventory, reports, removed-module proof, and source/test outputs.
- `canonical-comparison/`: trusted comparison decision.
- `published-target-readback/`: accepted transformed target run and publication read-back.
- `t168-candidate-source-inventory-9321715.json`: source hashes and usage records refreshed against the exact candidate.
- `inventory-refresh-summary.json`: rationale refresh diagnostics and retained hash mismatches.
- `test-report-attribution-audit.json`: exact-run XML audit and the new VaultViewModel regression result.
- `t168-vault-owner-evidence-navigation-9321715.md`: author-prepared source/test/run navigation note for the vault mutable-owner row; not a reviewer disposition.
- `t168-master-seed-provider-evidence-navigation-9321715.md`: author-prepared exact-candidate API/test/heap navigation note for the master-seed provider interface row; not a reviewer disposition.
- `t168-independent-review-response-template.csv`: 348 rows with reviewer-owned columns blank.
- heap-api29-20261205/: exact-candidate API 29 heap captures, analysis, manifest and source-usage navigation map.
- heap-api35-20261205/: sanitized exact-candidate API 35 heap evidence for four cohorts, manifest, analysis, and incomplete mnemonic/passkey attempt records.
- `clipboard-api29-20261205/`: exact-candidate API 29 sanitized clipboard observations and provenance manifest.
- `clipboard-api35-attempt-20261205/`, `clipboard-api35-retry-20261205/`, and `clipboard-api35-retry2-20261205/`: sanitized records of three incomplete API 35 attempts.
- `clipboard-api35-retry3-20261205/`, `clipboard-api35-process-termination-20261205/`, `clipboard-api35-process-death-20261205/`, `clipboard-api35-app-switch-20261205/`, and `clipboard-api35-app-switch-retry2-20261205/`: exact-candidate scheduled, ordinary process-termination, force-stop, and two app-switch attempts on the API 35 ATD emulator, with their distinct Passed / Observed / Unverified outcomes documented.
- `clipboard-api35-clipboard-replaced-20261205/`, `clipboard-api35-clipboard-replaced-retry2-20261205/`, and `clipboard-api35-clipboard-replaced-retry3-20261205/`: two old-controller missing-receipt attempts whose `Failed` labels are not product behavior findings, and a corrected-controller retry classified Unverified due to missing terminal outcome/timing.
- `clipboard-api35-evidence-manifest.json`: eight completed receipt hashes, device identity, per-run controller/classifier provenance, outcome distinctions, package cleanup, and scope limits.
- `independent-review-instructions.md`: review workflow and return artifacts.
- `SHA256SUMS.txt`: hashes for packet files other than the manifest itself.

The separate, sibling folder `t168-independent-review-response-9321715-YYYYMMDD/` should contain the reviewer’s completed CSV, disposition, findings, and final hashes. Leave the packet and blank template unchanged. T168 stays open pending required evidence and review.
