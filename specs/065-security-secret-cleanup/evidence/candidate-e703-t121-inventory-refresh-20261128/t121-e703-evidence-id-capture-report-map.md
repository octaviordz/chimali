# Candidate-e703 evidence-ID to capture-report mapping

## Result

An expanded read-only cross-reference matched exact test-suite simple-name tokens in the existing `evidence_ids` for the 347 unresolved historical-gap usages to suite names in the complete candidate-e703 Feature 058 capture. It links **85 usage rows** to **65 suites** and **687 unique reported test cases**. The 102 usage/suite links all point to passing suites with zero failures, errors, or skips.

The complete capture contains **297 suites / 1,902 passing tests** in **266 JUnit XML files**. It is run `360623b6-ee54-4bfc-9f16-30d54583fb6e`, bundle digest `29d4e6dc3edfa23725df2937ff7c16b7230ed7cf35f6359f5af6ee8598176a40`, retained locally at:

`D:\temp\sec065-t123-candidate-main-v3-20261128\360623b6-ee54-4bfc-9f16-30d54583fb6e`

The row-level link CSV carries the candidate source path/hash, matched evidence-ID reference, suite, test outcome counts, report-relative path and SHA-256. The suite report index pins every suite report. The XML files themselves remain in the retained capture bundle and are not duplicated into this sidecar.

## Matching method

For each of the 347 unresolved historical-gap IDs, the generator checks that the row path and current source hash match candidate e703. It reads that usage's recorded `evidence_ids`, then matches a suite only when the suite's simple class name appears as a complete token in one of those strings. It then verifies all 297 capture suite results and hashes each referenced XML file. The link is an auditable name match from a recorded evidence reference to a suite that ran in this candidate capture.

This map is supplemental to the narrower exact test-source class mapping of 25 usages / 24 suites / 75 cases. These are different matching methods and counts: the new map uses pre-existing evidence references (which can identify tests associated with production owners), while the narrower map requires the inventoried source itself to be a test class with an exact report match. Neither method establishes that a test assertion covers each applicable terminal outcome.

## Limits

The mapped tests' passing status does not close any historical gap or independently validate semantic adequacy, ownership, failure outcomes, platform/OEM behavior, provider/native copies, runtime retention, production signing, or heap/process erasure. The match establishes only that a class explicitly named in a usage's current evidence list has a passing report in the exact candidate-e703 capture. The 262 unresolved rows with no evidence-ID/report match remain unmapped by this method; the other 85 remain unresolved pending row-level assertion/outcome review and independent disposition.

No test was run for this cross-reference; it inspects the already completed candidate-e703 capture. No candidate source, capture bundle, accepted baseline, or independent-review response was modified.

## Reproduction and verification

- Generator: `map-t121-e703-evidence-id-report-links.ps1`
- Verifier: `verify-t121-e703-evidence-id-report-links.ps1`
- Row links: `t121-e703-historical-gap-evidence-id-report-links.csv`
- Suite/report pins: `t121-e703-candidate-run-test-suite-report-index.csv`
- Generation identity and totals: `evidence-id-report-link-generation.json`
- Verifier result: `evidence-id-report-link-verification.txt`

Both scripts require the exact clean candidate checkout, the e4 unresolved-gap crosswalk, and the retained e703 run bundle. The verifier rechecks candidate identity, every mapped source hash, all referenced evidence IDs, each report digest, suite outcomes, and aggregate counts. This is a structural/execution cross-reference only; it does not issue or carry forward reviewer dispositions.
