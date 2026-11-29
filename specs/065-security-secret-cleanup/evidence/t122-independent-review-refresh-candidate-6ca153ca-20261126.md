# T122 independent review refresh — candidate `6ca153ca`

## Candidate identity

- Commit: `6ca153ca3531c3336c007eec15ed63df2d21285f`
- Tree: `93d837dcb5244afc3714b30745d7e13efdd2ab2e`
- Parent/reviewed candidate: `35ce3b6b156bb33be842a360be3e918d6972eda3` / tree `7da64e73fc857541414ff440e78f779ca88a2790`
- Worktree: `C:\w\sec065-t123`; frozen and clean at candidate creation.
- Review status: **Pending**. This refresh does not change or replace the completed review record for candidate 35ce.

## Prior independent review

Candidate 35ce received 2 Accept, 52 Accept with limitation, 0 Needs correction, and 0 Unable to conclude across the 56-row diagnostic emitter register. The reviewer carried forward 54 rows from candidate 3b and reassessed rows 17 and 38. The complete response and evidence limits are recorded in `t122-independent-review-refresh-candidate-35ce3b-20261126.md`; those dispositions remain candidate-specific until explicitly carried forward to 6ca.

## Change scope from candidate 35ce

The exact `35ce..6ca` diff contains six paths. Only `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt` changes a production diagnostic-emitter source in the 56-row register (row 8). The other paths are its focused host test and candidate evidence/task documentation. Rows 17 and 38 and the other 53 production emitter sources are unchanged from 35ce.

Row 8 change: both direct `Log.println` calls are now inside an `isDebug` guard: completed performance summaries in `reportAccepted()` and the fixed incomplete-operation record in `disconnect()`. The direct sink remains separate from Kermit and its normal R8 logging treatment. The operation label remains a closed enum; no dynamic input or exception content was added.

Candidate source hashes:

- `BaselineMeasurements.kt`: `9F56C17A105A83799F559909B90248981D87CC47A625A923343B1DD0F081F840`.
- `BaselineMeasurementsPrivacyTest.kt`: `408C965F22E542294C0E345792217E6C1F4D17E4D39193D7558FF65BDB6979E6`.

The test now covers the operation summary and disconnect diagnostic under the runtime's debug/non-debug condition. The focused privacy test passed 2/2; the commit hook also passed KtLint, Detekt, release lint, compile, unit tests, and KMP Android host tests on the frozen source. The focused raw JUnit XML/report are retained under `evidence/t122-baseline-measurements-debug-gate-candidate-35ce3b-pre-refresh-20261126/`; its source digest predates the formatter's import-only ordering correction, while the frozen candidate's full host test gate passed after formatting. The Feature 058 candidate coverage capture completed as run `28d314d3-1e49-4e67-addf-733ae3870a3c` against target `99b2dd619625be9ac84f52e2fc976e83ea6dc6d8` on API 35. Collection, required tests and floors passed; the verifier returned overall **FAIL** because the required baseline comparison bundle was not provided (Compatibility Missing, Regression Failed, Integration Failed). The decision is at `C:\cov\sec065-t123-refresh-6ca153ca\assessments-6ca-candidate\decision.md`.

## Requested independent disposition

Please review the exact `35ce..6ca` source diff and the candidate 6ca files above. For the 56-row register:

1. Reassess row 8 on candidate 6ca: does the `isDebug` gate adequately resolve the prior direct-sink concern, and are the assertions sufficient for the stated scope?
2. State whether the other 55 candidate-35ce dispositions carry forward unchanged, or identify any row needing reassessment.
3. Record an explicit disposition for row 8 and any changed carry-forward row: Accept, Accept with limitation, Needs correction, or Unable to conclude; include the reviewer name/role/date and limits.

This is semantic diagnostic-emitter review only. It is not product-policy or release acceptance.

## Open gates unaffected by this refresh

- Row 54: the API 29 composite credential deletion stall remains unexplained. Candidate 6ca connected sequence checks passed 1/1 on API 29 and API 35. The first five direct API 29 repeats had one initial single-delete state assertion timeout (`error == null`) followed by four passes. An enhanced probe included repository-call/state/private-log details if it failed, but passed 11/11 fresh-install/repeat invocations without reproducing the failure. This is a different stage from the earlier delete-all assertion failure; the cause remains unknown. Details: `t122-viewmodel-delete-sequence-candidate-6ca153ca-20261126.md`.
- Row 56: product-owner confirmation of the R8-pruned HID advertising path's intended status remains open.
- No live Android HID host interaction has been demonstrated.
- Production signing and production runtime-destination checks across the emitter register remain undemonstrated; prior release probes used development signing.
- Complete remaining emitter/branch coverage and hosted integration remain open/unverified under the existing waiver.

The candidate 35ce response already documents the review limitations and test evidence bounds; this refresh must record any additional reviewer limits. No review result has been recorded for candidate 6ca yet.


