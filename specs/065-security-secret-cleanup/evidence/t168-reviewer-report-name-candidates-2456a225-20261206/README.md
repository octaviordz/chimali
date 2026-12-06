# Candidate report-name crosswalk — `2456a225`

This supplemental crosswalk checks candidate source basenames against unique JUnit suite class names in the exact candidate capture. It found report-presence candidates for 54 of the 272 review rows whose canonical template has `matching_suite_count=0`. Each listed XML path and digest is present in the sealed capture and its XML counters match the captured suite manifest. The `test_case_names` column lists the exact fully qualified testcase names extracted from that XML; these names help locate test behavior but do not establish relevance to the usage assertion.

A basename association does **not** establish that a test exercises the row's security assertion. The crosswalk makes no coverage claim and changes no reviewer-owned field. In particular, common filenames may map multiple platform usages to a single Android host test; the reviewer must assess platform scope and actual test behavior. The other 218 no-suite rows had no unique same-basename suite match and are not resolved by this crosswalk.

Candidate: `2456a2254ef597ccd63e5e34af9626a04c869720` / tree `a546944d4dbb5a92c428271ab05e4ab98bbc108f`; capture `24f1564c-3386-4f33-9bc8-99ab3c2b8b2c`. The original 348-row reviewer template remains unchanged.

See `reviewer-reassessment-request.md`. Run `python verify-report-name-candidates.py --refresh` only to regenerate; the default invocation verifies the committed crosswalk without modifying it.
