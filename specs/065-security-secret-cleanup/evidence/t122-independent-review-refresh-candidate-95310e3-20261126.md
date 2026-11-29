# T122 refreshed candidate review packet — `95310e3a`

## Candidate identity

- Commit: `95310e3adfb50d2806fd1af99d36610c6eae1477`
- Tree: `6026f9d07bc8619d2ab5c7df9978cc3f6e45e805`
- Branch: `codex/065-t122-bluetooth-hid-reviewed-fixes`
- Parent: `3b349c903db7fa495133d29e71d9ebc802980ef0`
- Candidate worktree was clean after the commit.

## Review context

The prior independent review of candidate `3b349c903db7fa495133d29e71d9ebc802980ef0` recorded 2 Accept, 52 Accept with limitation, and 2 Needs correction. Its record is preserved in `t122-independent-review-outcome-candidate-3b349c-20261126.md`; its 56-row matrix remains bound to that older commit and must not be edited to imply review of this candidate.

This candidate addresses the two reported corrections through one shared Bluetooth HID wrapper path. Please review the exact commit and confirm whether the earlier dispositions for unaffected paths remain applicable. Reassess rows 17 and 38 against the changed wrapper and transport behavior. Record reviewer name/role, date, evidence inspected, disposition and rationale in a new candidate-bound response record. This packet is a handoff; it is not independent acceptance.

## Corrections included

1. `BluetoothHidDeviceWrapper.initialize()` treats a `getProfileProxy()` false result as an initialization failure so configured retries can proceed. Permission exceptions are converted to typed failures and remain terminal rather than being retried.
2. Stale HID registration cleanup catches `SecurityException`, emits only a fixed diagnostic, and returns a typed Bluetooth permission failure. Registration is not attempted after that cleanup failure.
3. The transport lifecycle consumes the typed failure and reports failure with a fixed diagnostic instead of allowing the permission exception to escape.

Changed implementation and regression files:

- `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`
- `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapperPermissionFailureTest.kt`
- `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportLifecycleTest.kt`

## Verification on this candidate

- Focused wrapper and transport regressions passed, including exactly three retries after `getProfileProxy(false)`, stale-unregister permission failure handling, fixed diagnostic output, and suppression of subsequent registration.
- Full FIDO Android host suite passed: 1,372 tests across 175 reports, with 0 failures, 0 errors, and 0 skipped.
- The local pre-commit pipeline passed KtLint, Detekt, Release lint, Compile All, Unit Tests, and KMP Android Host Tests. Hosted integration remains Unverified.
- Candidate-mode evidence-index validation completed with 1,031 records, 0 errors, 3,782 artifact hashes, and 20/20 synthetic invalid examples rejected. This checks evidence structure and links; it is not overall Feature 065 acceptance or a T037 pass.
- No physical HID host interaction, production signing, production runtime-destination, rotated/fallback destination, or broad remaining emitter/branch matrix test was performed against `95310e3a`.

## T122 remains open

The changed source fixes the two code findings, but the new candidate still needs independent review. Remaining evidence gaps include live HID host behavior, production signing and runtime destinations, and remaining emitter/branch/destination coverage. Do not transfer old candidate evidence to this commit unless source, build and destination applicability are demonstrated or the affected probes are repeated. Do not mark T122 complete from this packet or from the candidate's build checks.

## Reviewer response

Pending. Add the reviewer-authored disposition and rationale here or in a separate response file bound to the commit and tree above. Include explicit limits and whether each of the earlier 54 dispositions is carried forward, revised, or requires renewed evidence.
