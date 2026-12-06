# Reviewer reassessment request — report attribution

Please reassess the ten rows listed in `unmapped-report-crosswalk.csv`. Their response fields state that there is no candidate-bound JUnit report, but the exact reports are present in the sealed `01b1d8a` capture and each report hash is listed in the crosswalk. The rows have zero mapped suites because the inventory-to-report crosswalk did not link them; this is distinct from the reports being absent.

Please update any changed row rationale to cite the report and retain `Unresolved` where its scope remains unsupported (for example Android UI/runtime, Compose/IME copies, heap lifetime, or zeroization). Do not infer acceptance merely from a passing host test. Record corrections in a reviewer-authored addendum, preserve the original response and packet, and recompute totals only if a disposition changes. T168 remains open.
