# T122 API 29 deletion-repeat review — candidate e70363d9

**Review status:** Independent disposition recorded (Row 54: Accept with limitation; Overall T122: Complete with limitations).
**Candidate:** `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`.
**Purpose:** Review the new physical API 29 repeat as scoped evidence for T122 matrix row 54 and decide whether the reconciled T122 task may close with the explicit limitations below. This packet does not claim that the earlier timeout is explained or resolved.

## Evidence under review

- Physical device: Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- Exact production source: `CredentialManagementViewModel.kt`, SHA-256 `819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d`.
- New exact-e703 probe report: `candidate-e703-t122-api29-delete-rerun-20261128/README.md`, SHA-256 `3710891e8612e0cb094af7f09db1fee2c85ed3c197c7e5fc0273a7c4a4bcb459`.
- Repeated-run summary: `candidate-e703-t122-api29-delete-rerun-20261128/rerun-summary.txt`, SHA-256 `7a386b4d7d9ee1123bb2687c5dca1e7d731afa62cad4cf1b30cf52c011372b83`.
- Evidence manifest: `candidate-e703-t122-api29-delete-rerun-20261128/SHA256SUMS.txt`, SHA-256 `619595c68c0e459c2c3e3cd1ba3aa4587ebc57a24f71d06a516397ad658979c0`.
- Original failure record: `candidate-6ca-t122-viewmodel-delete-api29-api35-20261126/api29-five-direct-repeats.txt`, SHA-256 `031fab2400c7ca131f4e01f1c71e358c62b5d9fa90a5d760015f0847e4b59a2f`.
- Detailed earlier probe context: `t122-viewmodel-delete-sequence-candidate-6ca153ca-20261126.md`.

## Observation and limits

The earlier API 29 sequence had one failure in five attempts. It was a real test assertion timeout: after the 10-second observation window, the ViewModel error was still `null` instead of `Failed to delete credential`. The available failure output did not capture repository-call, ViewModel-loading, or private-log state, so it does not establish why the transition failed to appear.

The new exact-e703 probe passed a smoke run and 11/11 repeated synthetic sequences spanning single-delete, delete-all, and pending-removal failures. Each invocation used synthetic errors and a unique marker. The earlier single-delete state timeout did not recur. A separate fresh-install series then passed 5/5 first instrumentation invocations after installing both isolated APKs; its results are detailed below.

The diagnostic APK was development-signed and used temporary broad R8 keep rules to preserve a test seam across the target/test APK boundary. Thus, this run does not establish production R8/signing behavior, physical database deletion behavior, or operation on other devices. Initial harness/R8 setup failures occurred before the sequence ran and are retained separately, not counted as behavioral failures.

## Independent reviewer request

Please verify the candidate/source identity, the original timeout record, and the new run outputs/hashes. Then disposition only whether the new repeat is acceptable evidence for the stated limited claim:

> On the physical Mi A2/API 29, the exact-e703 synthetic ViewModel sequence passed 11/11 repeats after a smoke run and passed 5/5 first invocations after fresh APK install; the earlier one-in-five single-delete state timeout was not reproduced and remains unexplained. One additional attempt stalled during target-APK installation before instrumentation and is excluded from the test result.

Please do not infer that the timeout was caused by the test harness, fixed by the new run, or impossible in production. Preserve the development-signing, temporary R8 seam, single-device, synthetic-repository, and no-real-deletion limitations. If the evidence is inadequate, identify the missing artifact or method needed to assess this limited claim.

## Fresh-install first-invocation supplement — 2026-11-28

After the 11/11 post-smoke repeat, the exact-e703 target and instrumentation APKs were built again in a temporary detached worktree with the same synthetic probe, isolated package IDs, development signing, and broad temporary R8 keep seam. Five cycles each installed both APKs anew and immediately ran the test as the first instrumentation invocation after install. All five passed. The prior anomaly also occurred on the first direct invocation after installation, so this series specifically exercises that condition; it does not explain why the earlier one-in-five first invocation timed out.

An attempted sixth cycle stalled in `adb install` before the target package appeared and before instrumentation was invoked. The phone remained responsive, and both probe package IDs were absent after stopping the stuck install. This is a setup stall, not a deletion-test result. See `candidate-e703-t122-api29-cold-first-run-20261128/attempt-06-install-stalled.txt`.

- Cold first-run report: `candidate-e703-t122-api29-cold-first-run-20261128/README.md`, SHA-256 `b73173f0ac9a41e17f9103e8303262b2e0d04394a6ee2f20550a0f31c408af9f`.
- Five-run summary: `candidate-e703-t122-api29-cold-first-run-20261128/cold-first-run-summary.json`, SHA-256 `e7ef257a12659a1085004d18b1544f93905d4b43e2067496f9156087627eac82`.
- Evidence manifest: `candidate-e703-t122-api29-cold-first-run-20261128/SHA256SUMS.txt`, SHA-256 `da69a158402946474ee2a72574da7bef8f463606fd1ef676b4b47e4136ccb33e`; all ten listed files verify.

Please include this supplement in your narrow evidence-adequacy disposition. Do not count the stalled install as a test attempt or as evidence about deletion behavior.

## Overall T122 disposition requested

The prior independent e703 review accepted carry-forward of all 56 source-row dispositions (2 Accept, 54 Accept with limitation) and accepted the exact-e703 API 35 direct-Logcat probes with limitations. This review packet adds exact-e703 physical API 29 deletion evidence. The full source/evidence reconciliation and its limits are in `t122-source-equivalence-and-candidate70-logcat-review-candidate-e70363d9-20261128.md`; the 56-row matrix and e703 evidence crosswalks are linked there.

The following conditions remain explicitly unverified or incomplete:

- No live Bluetooth HID ceremony with an external FIDO host was performed.
- No production signing key was available for the diagnostic release probes; temporary R8 keep seams were used, so production R8/signing behavior is unverified.
- OEM/runtime destination behavior beyond the tested physical API 29 Mi A2 and API 33 Motorola cohorts is unverified; API 35 observations used an AOSP emulator.
- Five active rows remain without a same-module source/test suite-name match (rows 9, 11, 12, 20, and 48); cited row-specific evidence exists, but its assertions and limits must be assessed using the matrix rather than inferred from suite names. Hosted execution remains waived and Unverified.
- The strict exact-e703 target/candidate coverage comparison passes against target run `0f359071`, but canonical accepted-baseline refresh/publication is still pending under T123.

Please record a separate overall T122 disposition: may T122 be marked **Complete with limitations** while preserving each item above as Unverified and keeping overall release acceptance separate? If not, identify the specific T122 requirement that remains unsatisfied and the candidate-bound evidence needed to satisfy it. Do not treat T122 closure as acceptance of T121, T123, hosted execution, or the overall release.

## Reviewer record

### Row 54 API 29 evidence adequacy

- Reviewer / role: Independent security reviewer (Antigravity session `6e9636da`) — independent semantic/evidence reviewer, not implementer, policy acceptor, or production signing authority
- Review date: 2026-11-29 (evidence artifacts dated 2026-11-28)
- Disposition: **Accept with limitation**
- Rationale (identify which candidate/source/run hashes were checked): Verified git commit `e70363d947cf8245d59dd750fe6294daf93f0a21` and tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`. Verified git blob SHA-256 of `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt` at `e70363d9` is `819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d` (matching candidate `6ca153ca`). Verified original failure record `candidate-6ca-t122-viewmodel-delete-api29-api35-20261126/api29-five-direct-repeats.txt` (`031fab2400c7ca131f4e01f1c71e358c62b5d9fa90a5d760015f0847e4b59a2f`), confirming `RUN 1` failed at `10.055s` with `AssertionError: The ViewModel exposes only its fixed error expected:<Failed to delete credential> but was:<null>` and `RUN 2`–`RUN 5` passed. Verified `candidate-e703-t122-api29-delete-rerun-20261128/README.md` (`3710891e8612e0cb094af7f09db1fee2c85ed3c197c7e5fc0273a7c4a4bcb459`), `rerun-summary.txt` (`7a386b4d7d9ee1123bb2687c5dca1e7d731afa62cad4cf1b30cf52c011372b83`), and all 32 entries in `SHA256SUMS.txt` (`619595c68c0e459c2c3e3cd1ba3aa4587ebc57a24f71d06a516397ad658979c0`; 32/32 OK), confirming 11/11 post-smoke passes on physical Mi A2 / API 29 (`2ac6876`). Verified `candidate-e703-t122-api29-cold-first-run-20261128/README.md` (`b73173f0ac9a41e17f9103e8303262b2e0d04394a6ee2f20550a0f31c408af9f`), `cold-first-run-summary.json` (`e7ef257a12659a1085004d18b1544f93905d4b43e2067496f9156087627eac82`), and all 10 entries in `SHA256SUMS.txt` (`da69a158402946474ee2a72574da7bef8f463606fd1ef676b4b47e4136ccb33e`; 10/10 OK), confirming 5/5 passes on fresh install + immediate first instrumentation invocation; `attempt-06-install-stalled.txt` stalled in `adb install` before target package installation or instrumentation and is properly excluded from the test denominator. Together, these adequately support the stated limited claim.
- Accepted limits: Earlier 1-in-5 single-delete state assertion timeout (`error == null` after 10s) on `6ca153ca` was not reproduced and remains unexplained (not attributed to the test harness, not considered fixed, and not ruled out in production); development-signed (`devRelease`) APKs; temporary broad R8 keep seam across the target/test boundary; single physical device (Xiaomi Mi A2 / Android 10 / API 29); synthetic `CredentialRepository` errors; and no real/physical database credential deletion.
- Required follow-up, if any: None required for this narrow evidence-adequacy claim; retain the unexplained 1-in-5 timeout and all diagnostic-build/signing/R8/device limits in the T122 record.

### Overall T122 closure

- Reviewer / role: Independent security reviewer (Antigravity session `6e9636da`) — independent semantic/evidence reviewer, not implementer, policy acceptor, or production signing authority
- Review date: 2026-11-29
- Disposition: **Complete with limitations**
- Rationale: All 56 source-matrix rows in `t122-source-equivalence-and-candidate70-logcat-review-candidate-e70363d9-20261128.md` are Git-blob verified for candidate `e70363d947cf8245d59dd750fe6294daf93f0a21` with 0 `Needs correction` rows (2 Accept, 54 Accept with limitation). Candidate-bound runtime evidence for `e70363d9` covers both the API 35 direct-Logcat `diagnosticDebug`/`diagnosticRelease` probes and the physical Mi A2 / API 29 deletion-sequence 11/11 repeat + 5/5 fresh-install first-invocation series, all independently dispositioned as Accept with limitation. Execution traceability against the `e70363d9` full-capture (`360623b6`) and strict target/candidate coverage comparison against `0f359071` are complete and cross-referenced. Remaining gaps are explicit environmental, tooling, or separate-task boundaries rather than unexecuted T122 reconciliation work.
- Limits explicitly accepted as Unverified:
  - No live Bluetooth HID ceremony with an external FIDO host was performed (`Unverified`).
  - No production signing key was available for diagnostic release probes and temporary R8 keep seams were used; production R8 and production-signed runtime behavior remain `Unverified`.
  - OEM/runtime destination behavior beyond the tested physical API 29 Mi A2 and API 33 Motorola cohorts is `Unverified`; API 35 observations used an AOSP emulator.
  - Five active rows (rows 9, 11, 12, 20, and 48) remain without a same-module source/test suite-name match (retained with their cited matrix evidence and limits); hosted execution remains waived and `Unverified`.
  - The earlier 1-in-5 API 29 single-delete state assertion timeout (`error == null`) on `6ca153ca` remains unexplained and `Unresolved`.
  - Canonical accepted-baseline refresh/publication remains pending under T123.
- If T122 remains open, exact unmet T122 criterion and required candidate-bound evidence: N/A — T122 may close as **Complete with limitations** while preserving all items above as `Unverified` / `Unresolved`.
- Confirmation that this disposition does not mean overall release acceptance: Confirmed. Closing T122 as **Complete with limitations** does **not** constitute acceptance of T121, T123 (canonical baseline publication/owner approval), hosted execution, production signing/R8 behavior, or overall release readiness.
