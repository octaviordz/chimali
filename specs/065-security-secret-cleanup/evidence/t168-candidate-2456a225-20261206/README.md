# T168 Candidate Evidence — `2456a225`

## Disposition

This packet supports independent reassessment of candidate `2456a2254ef597ccd63e5e34af9626a04c869720` (tree `a546944d4dbb5a92c428271ab05e4ab98bbc108f`). T168 remains **Open**. The packet does not approve integration or release.

The exact-candidate coverage run completed with **305 suites / 1,947 cases**: 1,943 passed, 4 expected skips, 0 failures, and 0 errors. Repository instruction coverage is **68.328%** (106,996 / 156,591). The trusted comparison against the published transformed target passed floors, compatibility, regression, and the explicit removed-module proof. The result is `TransformedTargetComparisonOnly`; `promotion_eligible=false`, publication is pending, and integration remains unverified.

## Bound identities

- Candidate commit/tree: `2456a2254ef597ccd63e5e34af9626a04c869720` / `a546944d4dbb5a92c428271ab05e4ab98bbc108f`
- Candidate capture: `24f1564c-3386-4f33-9bc8-99ab3c2b8b2c`, API 35 AOSP ATD (`emulator-5554`)
- Trusted harness commit/tree: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`
- Original protected target commit/tree: `f1fd56baf8641cea99edc7fafa8725fdda21044c` / `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`
- Published transformed target commit/tree: `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / `8830363360905650fdf8206b1e5f30a6b8a4d62c`, AGP `9.5.1`
- Accepted target run: `5826020c-430c-4dc2-82cd-3bee8014a5ae`
- Published target read-back and accepted index: `../t168-candidate-01b1d8a-20261206/published-target-readback/`

## New exact-candidate evidence

- `candidate-run/` contains the full sealed capture, including reports, counters, inventory, and the removal proof bound to this exact candidate and the published target inventory.
- `canonical-comparison/` contains the trusted comparison decision. It records `TransformedTargetComparisonOnly`, `Compatible`, `Passed` regression, and no unmet reasons.
- `t168-independent-review-response-template.csv` contains all 348 inventory rows with reviewer-owned fields blank. Candidate-owned test/report mappings now point directly to the exact candidate SQLDelight query tests and the interface-typed credential repository tests.
- `t168-candidate-source-inventory-2456a225.json` binds the 731 source-file and 637 usage inventory to this candidate.
- `heap-api29-api35-20261206/` contains ten exact-candidate synthetic heap runs (40 HPROFs analyzed) with sanitized reports and raw digest bindings. `clipboard-api29-api35-20261206/` contains sixteen exact-candidate synthetic clipboard observations, including repeated-copy, explicit-clear, and sleep/wake cases. The first API 29 secure-keyguard sleep/wake attempt remains `Unverified`; a separate retry passed the available-observation safe-skip case after the owner unlocked the device. The owner-authorized post-test clear receipt remains separate from automatic cleanup evidence. Both supplements have nested SHA-256 manifests; raw outputs remain restricted outside Git.
- `../t168-clipboard-di-wiring-review-2456a225-20261206/` is a focused, checksummed handoff for `U-APP-CLIPBOARD-DI-001`. It binds the production application graph assertion and both isolated Koin module orders to the exact candidate report; only the named test case is attributed. Its reviewer disposition is pending.

The candidate adds `SensitiveSqlDelightQueriesTest`, which exercises generated consent, relying-party, and passkey SQLDelight queries against in-memory SQLite. It checks the BLOB-backed fields and confirms the removed `get_top_relying_parties` generated query is absent. The exact run includes its 3/3 passing report. The `CredentialRepositoryImplTest` fixture is typed as the public `CredentialRepository` interface; the exact run includes its 15 passing cases.

## Review limits

The independent review and 53-row report-attribution addendum for `01b1d8a` apply only to that earlier candidate. Their dispositions are **not transferred** to `2456a225`. All 348 reviewer rows in this packet are blank and require exact-candidate reassessment. A separate report-presence crosswalk at `../t168-reviewer-report-name-candidates-2456a225-20261206/` verified unique same-basename suites and report digests for 54 of the 272 rows with zero mapped suites. Its `test_case_names` column lists exact names from the hashed XML reports to aid review; it makes no coverage claim and does not change reviewer fields.

Candidate-specific clipboard and heap supplements are under `clipboard-api29-api35-20261206/` and `heap-api29-api35-20261206/`. Scheduled cleanup, repeated-copy cleanup, explicit user clear, and safe ownership skips passed in the documented synthetic cases. API 29 locked-sleep attempt 1 remains `Unverified` because the secure keyguard blocked observation; attempt 2 passed the safe-skip behavior after the owner unlocked the phone, and the observer then verified ownership-checked absence. API 35 sleep/wake also safely skipped cleanup when ownership was unavailable and the observer verified absence. Ordinary process termination was `Observed` with the marker remaining past 30 seconds, and force-stop remains `Unverified` without a target terminal receipt. The owner-authorized post-test clear receipt remains a separate intervention and does not upgrade the first locked-sleep attempt. Ten heap cohorts found no synthetic targets reachable from enumerated strong roots at disposal/deletion or terminal checkpoints, while unrooted matches remain of unknown origin. These results are bounded to the isolated test variants and two Android environments; they do not prove physical, native, provider, OS, or production R8/signing erasure. Do not transfer older `01b1d8a` clipboard/heap results or dispositions. Live HID ceremony, hosted integration, iOS, and remaining platform/provider/storage claims also remain unverified or unresolved. The capture also reported `run-as: unknown package: com.chimali.fido2.test` while trying to remove a temporary test-filter file; removal at capture end was not confirmed. A later read-only check found the run-specific staged file absent and the test package not installed, but could not inspect the package-private path. See `../t168-filter-cleanup-postcheck-2456a225-20261206/`; the original capture-time cleanup outcome remains unverified.

In particular, the six rows kept unresolved by the `01b1d8a` addendum remain subject to review here. The SQLDelight and repository API rows now have more directly relevant exact-candidate tests and reports. Separate two-phase `shrunkDebug` process-restart supplements are available for API 35 (`../t168-process-restart-followup-2456a225-20261206/`) and physical Mi A2/API 29 (`../t168-process-restart-api29-followup-2456a225-20261206/`). Together they ask for narrow reassessment of `U-APP-PROCESS-RESTART-TEST-001` and retain the production R8/signing limits. The iOS `BuildVariant` row still has no iOS build/runtime evidence in this Android run. The independent reviewer must decide whether each test supports its precise assertion and must record any remaining platform, heap, driver, or erasure limits.

The focused clipboard DI handoff is also pending independent reassessment. It supports at most production Koin binding resolution and module-order compatibility; it says nothing about clipboard data publication or lifecycle behavior.

## Packet integrity

Run `python verify-candidate-packet.py`, `python verify-candidate-source-inventory.py`, and `python verify-runtime-supplements.py` from this directory. The runtime verifier requires access to the restricted raw paths listed in the supplement manifests. `SHA256SUMS.txt` covers every packet file except itself.
