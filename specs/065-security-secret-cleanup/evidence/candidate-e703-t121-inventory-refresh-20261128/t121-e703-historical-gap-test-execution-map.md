# Candidate-e703 current-run mapping for T121 historical outcome gaps

## Result

The original historical register's 347 usages still requiring outcome re-execution were cross-referenced to frozen candidate e703 and the existing Feature 058 capture `360623b6-ee54-4bfc-9f16-30d54583fb6e`. The conservative direct-class method maps **25 of 67 test-source usage rows** to **24 exact test suites** in the capture. Those mapped suites contain **75 tests, all with zero failures, errors, or skips**. The remaining **42 test-source rows** have no exact suite-name match in the retained reports. The other **280 rows** point to non-test source files; this direct-class method does not map their relevant tests.

The 12 changed-source rows that overlap the historic gaps include **6 of 12** mapped test-source rows. Exact per-usage source hashes, old disposition context, suite names, outcome counts, report names and SHA-256 pins are in `t121-e703-historical-gap-test-execution-map.csv`.

## Method and limits

For each of the 347 unresolved IDs, the map verifies the current candidate-e703 inventory path and source hash. Where the source itself is in a test source set, declared package/class names are matched exactly against JUnit XML suite names from the full candidate-e703 capture. Only exact class-name matches count. The three supporting XML files are retained in this sidecar; the FIDO2 API 35 report is shared with the earlier changed-row crosswalk to avoid duplicate copies.

The focused changed-source map relates three additional production-source usage rows to corresponding test suites through explicit source-to-test evidence; they are not counted as direct source-class matches in this conservative broad map.

This is **execution mapping only**. It does not prove that any matched assertion addresses every applicable terminal outcome, establish independent semantic review, or close a single historical gap. No matching suite means this capture has no direct class-name report mapping for that source; it does not prove the class was never exercised indirectly. Production-owner rows require source/test relationship review. Provider/native, platform/OEM, heap/process, production-signed runtime and other outcome limits remain open. T121 remains unchecked.

## Retained report files

- `TEST-dev35-app-shrunkDebug-20261128.xml` — SHA-256 `5a86d130c3adf195ff5f69e0e98624489a8196a0129a6d46b9ce0a562b2055ad`.
- `TEST-dev35-core-common-androidMain-20261128.xml` — SHA-256 `0c245158ce3089ef89ad0a14b30ff7af322594aa2e5c8f722f207173ffc5d23b`.
- `TEST-dev35-fido2-connected-20261128.xml` — SHA-256 `18b7bd3c56ba743983d477142ced6f85f9d3e230d949ca1558636b5fa30c94ff`.

Structural counts: unresolved IDs=347; test-source rows=67; direct matching rows=25; test-source rows without match=42; non-test rows not direct-mapped=280; suites=24; mapped tests=75; changed historical rows with direct match=6/12.

## Changed and new source rows

All 17 rows in the candidate-e703 review delta now have a source-bound capture cross-reference. Fourteen usage rows link to 14 suites / 101 passing cases; three lack an exact report-name match and remain explicitly listed. The isolated diagnosticRelease direct-Logcat probe is separately identified from the Feature 058 full run. See `t121-e703-changed-usage-capture-map.md` and its CSV. This is execution mapping only and does not close the pending changed-source review.

## Supplemental evidence-ID report cross-reference

The full candidate-e703 capture report bundle was also cross-referenced against each usage's recorded `evidence_ids`. Exact suite-class tokens map 85 of the 347 unresolved usages to 65 suites / 687 unique passing cases. This wider name-based mapping is supplemental and does not establish assertion adequacy or close any owner/outcome gap. See `t121-e703-evidence-id-capture-report-map.md`, its row-level CSV, complete suite/report hash index and verifier output. It uses all 297 suites / 1,902 passing cases from the pinned candidate-e703 capture; the 266 source XML files remain in the external run bundle identified in that record.
