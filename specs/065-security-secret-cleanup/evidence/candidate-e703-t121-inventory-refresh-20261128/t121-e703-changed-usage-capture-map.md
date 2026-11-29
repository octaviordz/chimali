# Candidate-e703 capture mapping for T121 changed/new usages

## Result

The 17 changed or newly added T121 usage rows in `t121-e703-review-delta.csv` were cross-referenced to frozen candidate e703 and the full Feature 058 capture. Fourteen usage rows have a candidate-e703 test result name/report match across 14 unique suites and 101 unique test cases, all passing. The additional direct-sink row includes its separate isolated candidate-e703 `diagnosticRelease` API 35 probe (1/1 passing); that probe is distinguished from the full capture.

The three rows without a report-name match are `U-APP-MNEMONIC-LEAK-TEST-001`, `U-CLIP-OBSERVER-ISOLATION-TEST-001`, and `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001`. A missing exact class/evidence-name match does not prove that the usage was not exercised indirectly. Their exact e703 source hashes and prior e4 hashes remain in the CSV; the reviewer must assess relevant existing assertions and identify any additional current-candidate observation needed.

## Method

The generator checks exact clean e4 and e703 checkout identities, verifies every changed-row source hash against both checkout and refreshed candidate inventory (or confirms the new VaultState test did not exist in e4), and links test-source rows only by exact source-class/suite-name match. For production-source rows it links only exact test-suite class-name tokens recorded in that usage's `evidence_ids`. Each full-capture JUnit XML hash and passing count is verified against the 297-suite candidate-e703 report index and retained run bundle. `U-APP-DIAG-DIRECT-SINK-TEST-001` is separately matched to the pinned diagnosticRelease source hash and 1/1 instrumentation output.

## Limits

This is candidate-bound source identity and test execution mapping, not independent semantic review. It does not decide that a test's assertions cover every applicable terminal outcome, close any owner/outcome gap, or establish provider/native/platform/OEM, runtime retention, production-signing, or heap/process erasure behavior. All 16 changed existing rows still require reassessment; the new VaultState row still requires review. T121 remains unchecked.

No test was run to create this map; it consumes retained candidate-e703 capture reports and the already retained direct-Logcat instrumentation output.

## Reproduction

Run `map-t121-e703-changed-usage-capture.ps1` with the exact clean e4/e703 worktrees, this sidecar, the retained e703 Feature 058 capture bundle, and `candidate-e703-t122-direct-logcat-api35-20261128/`. The script regenerates the CSV and verification output while validating source, report and instrumentation hashes.
