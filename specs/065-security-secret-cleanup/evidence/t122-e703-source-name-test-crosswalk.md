# T122 e703 source/test cross-reference

## Scope

This supplement examines the 22 rows that lack an exact suite-name token in their recorded `evidence_ids` within the candidate-e703 full-capture report index. It links a report only when the production declaration matches the source basename and the test is in the same module. The test link must be one of: same package with the production basename plus a test suffix; same package with the exact production basename token in its source; or an exact import of the production fully-qualified name. The report suite simple name must exactly match the test source basename or be a nested JUnit suite under that basename.

The map verified 52 row-to-suite links covering 16 of the 22 rows, 44 unique suites, and 392 unique passing test cases. The matching matrix rows are 2, 3, 4, 6, 8, 10, 14, 18, 19, 23, 27, 42, 43, 44, 49, and 55.

| T122 rows | Production/test/report links |
|---|---|
| 2, 3, 4, 6, 8, 10, 14, 18, 19, 23, 27, 42, 43, 44, 49, 55 | Exact paths, test-source hashes, suite names, per-suite counts and report digests are in `t122-e703-source-name-test-crosswalk.csv`. |

The generator/verifier binds each production and test source to the e703 inventory, confirms T122 source-equivalence records, confirms the exact JUnit suite name or nested-suite prefix, and verifies retained report digests and passing counts against the exact e703 capture bundle.

## Limits

This is an execution cross-reference based on same-module/package filenames, textual source-name tokens, or exact fully-qualified imports plus an exact suite name. It is not parser-level dependency analysis or a review of test assertions. A passing related suite does not establish that it exercises the T122 emitter, destination, sensitive transformations, failure path, or terminal outcomes. Rows 9, 11, 12, 20, 48, and 56 remain unmatched under this rule; row 56 is retired, while the other five remain active. Lack of a match does not establish that they lack tests or other evidence. The original evidence-ID mapping and all 89 cited row-specific evidence files remain unchanged.

No product tests were run to create this map. It uses the retained candidate-e703 Feature 058 capture and does not close any T122 reviewer disposition, physical API 29/live HID requirement, production-signing/runtime limitation, or hosted integration waiver. T122 remains open.

## Verification

- Candidate: `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`.
- Capture: `360623b6-ee54-4bfc-9f16-30d54583fb6e`; 297 suites / 1,902 passing tests.
- Run `verify-t122-e703-source-name-test-crosswalk.ps1` with the candidate, candidate evidence sidecar, source-equivalence CSV, 22-row worklist, and retained bundle paths to reproduce the 11-row result.
- Verification output: `t122-e703-source-name-test-crosswalk-verification.txt`.
