# Independent reviewer instructions — candidate `43aa3a9`

Review the exact candidate, capture, and decision in `candidate-binding.json`. The prior independent review of `9972d843` is included under `prior-review/`. Do not edit those prior artifacts or the sealed candidate capture files.

## Required review record

1. Complete all five reviewer fields for each of the 17 rows in `reassessment-template.csv`.
2. For every row in `carry-forward-main-template.csv`, explicitly accept or reject carry-forward of its `9972d843` disposition and provide a brief rationale. The template proves the candidate source path is unchanged or remains removed; it does not automatically carry forward runtime or heap evidence.
3. Complete `carry-forward-removals-template.csv` for all six previously removed legacy Passkey usages.
4. Complete `reviewer-disposition-template.md` with reviewer identity/role, date, exact candidate/tree/run, overall disposition, and limitations.

## Scope and evidence limits

- Candidate delta: 17 non-document source paths from `9972d843`; exact changes are in `candidate-source-delta.patch`.
- The exact candidate capture completed with test status `Passed`. Its canonical comparison reports `Passed`, floors `Passed`, regression `Passed`, and compatibility `Compatible`.
- This is comparison-only against transformed target `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tested tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`, AGP 9.5.1. The target is not represented as an unmodified main build.
- `promotion_eligible` is `false`; publication remains `Pending`; integration is `Unverified`. Do not grant integration or release approval.
- The `:core:bluetooth` proof records `RemovedFromCandidate` and preserves target counts; it does not waive the fail-closed missing/unmapped module rules.
- The canonical 43aa capture does not contain a `SensitiveDetailScreenDisposalTest` report. Separate exact-candidate supplements include an API 35 ATD run (`supplemental-vault-detail-api35/`) and a later joint run (`supplemental-vault-detail-api29-api35/`) with 6/6 synthetic disposal/replacement cases passing on physical Mi A2/API 29 and 6/6 on API 35 ATD. Gradle selected both connected devices despite an injected Mi A2 serial; inspect both reports and the invocation transcript. Treat these as separate debug instrumentation runs, not canonical coverage; retain the no-heap/no-provider/no-production-R8 limits.
- `supplemental-clipboard-process-term-api29/` is a separate exact-candidate synthetic clipboard observation on Mi A2/API 29 and API 35 ATD. After ordinary `am kill` and beyond the 30-second deadline, the independent observer found the sensitive-flagged marker still present and no target terminal cleanup outcome on both cohorts. It then performed ownership-checked cleanup and verified absence. Review it only as evidence about clipboard persistence after ordinary process termination on these two cohorts; it does not prove the app clears after process death, force-stop behavior, or broader platform behavior. The linked rows are identified in the new `candidate43aa_supplemental_evidence` column of the carry-forward CSV; reviewer carry-forward decisions and rationales remain blank.
- supplemental-heap-api29-api35/ is a separate exact-candidate synthetic heap audit (five cohorts × API 29 Mi A2 and API 35 ATD; 40 HPROFs). All 10 instrumentation invocations passed 1/1; the candidate-bound inspector found rooted target markers while active and zero rooted target markers at disposal/deletion/terminal checkpoints, with rooted positive controls in all dumps. Unrooted target matches remain and may have unknown origin. This is not proof of byte-level zeroization, object absence, ART/native/provider/OS erasure, persistence/WAL/media erasure, or production R8/signing. Raw HPROFs and marker dictionaries remain in the restricted D:\temp\SEC065-heap-candidate-43aa3a9-20261209 directory; the packet contains only aggregate counts and hashes. The mapped rows are explicitly called out in candidate43aa_heap_evidence and the focused-row evidence paths. Treat the supplement as bounded supporting evidence only; it does not automatically disposition any row.
- The prior 9972 response hashes match. Its full packet verifier currently fails in this checkout because a local ignored `app/build/outputs/apk/shrunkDebug/app-shrunkDebug.apk` differs from the APK hash recorded by the API 29 process-restart supplement; the instrumentation APK matches. Do not change the sealed response to hide this discrepancy.

T168 remains open until this candidate-specific review and all other required gates are complete.
