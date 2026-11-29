# T122 refreshed-candidate review handoff — `8eaa276d`

## Candidate identity

- Commit: `8eaa276dfe282c937e4d499af3b4bbce47e63dc2`
- Tree: `44f7346825f2450688b14039a75eb3af0ec42baa`
- Branch: `codex/065-t122-bluetooth-hid-reviewed-fixes`
- Parent: `60aa30180ed3446a7cc1ac1c68f755af6c4db4a4`
- Worktree was clean after the commit.

This packet supersedes the pending handoff for `95310e3a` as the current candidate reference. The earlier candidate packet and review records remain unchanged and bound to their stated commits.

## Review context

Candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` received 2 Accept, 52 Accept with limitation, and 2 Needs correction across the 56-row T122 review matrix. Rows 17 and 38 identified stale-registration cleanup allowing `SecurityException` to escape without a fixed diagnostic/result; row 17 also identified a false `getProfileProxy()` return that did not use the configured retry policy. The reviewer outcome is recorded in `t122-independent-review-outcome-candidate-3b349c-20261126.md`.

## Candidate changes relevant to the corrections

The fixes introduced in parent candidate `95310e3a` remain in this candidate:

1. `BluetoothHidDeviceWrapper.initialize()` treats `getProfileProxy()` false as a failed attempt so configured retries run; permission exceptions become typed failures and are terminal.
2. Stale HID registration cleanup catches `SecurityException`, emits a fixed diagnostic, returns a typed Bluetooth permission failure, and does not continue registration.
3. The transport lifecycle consumes that typed failure and reports failure with a fixed diagnostic.

This candidate also contains subsequent FIDO test-suite stabilization and prompt accessibility corrections. Those later changes are included in the exact commit/tree above; reviewers should assess the final tree rather than assume the `95310e3a` packet covers it.

## Verification

- The commit's local pre-commit pipeline passed KtLint, Detekt, Release lint, Compile All, Unit Tests, and KMP Android Host Tests. Hosted integration remains Unverified.
- The full FIDO Android host suite passed on the preceding candidate `95310e3a` (1,372 tests across 175 reports, 0 failures/errors/skips). The final commit reran the repository's local gates successfully; device coverage is not established by host results.
- API 29 Mi A2 and API 35 AOSP emulator are available, but this packet does not claim a live HID host interaction or refreshed diagnosticRelease run on `8eaa276d`.
- No production signing/runtime destination, current-and-rotated crash-file, fallback/direct-sink, or complete remaining-emitter/branch matrix evidence is established for this candidate.

## Reviewer actions requested

Review the exact commit and tree above. Reassess rows 17 and 38 against the changed wrapper/transport path; for the other 54 rows, state which earlier dispositions remain applicable, which change, and which require candidate-bound evidence. Record reviewer name/role, date, evidence inspected, disposition, rationale, and explicit limitations in a response artifact bound to this commit and tree. Do not infer acceptance from the previous candidate review or from local build gates.

## Current disposition

Independent review of `8eaa276d` is pending. T122 remains open for that review and for candidate-applicable live HID behavior, production signing/runtime destinations, and remaining emitter/branch/destination coverage.
