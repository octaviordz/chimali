# T168 candidate refresh review packet — 0de1089

## Review requested

Please independently review exact candidate `0de10891578078bb1f527f825dcfa5c97d3b78af` (tree `1a6f7faf618622be1eddb57a4f1a0a307ff0ef37`), captured in run `b76b4403-79e7-4523-8cb9-e3eb2fed0d7c`. This packet supersedes the prior 988b9fe candidate packet for current source review; it does not alter or replace prior candidate packets or their review records. Review the 348-row template against the effective 237200aa response. Reassess the six affected usage IDs and carry forward unchanged dispositions only after confirming their evidence remains applicable. This is not integration, publication, or release approval.

## Candidate changes since independently reviewed candidate 237200aa

The source/test delta is hash-bound in `candidate-source-delta.json` and `candidate-source-delta.patch`. It covers seven paths and six usage IDs:

- `user_preferences.proto` adds Bluetooth fields 9 and 10 (`U-PREF-PROTO-SEED-001`).
- `GetUserConsentUseCase.kt` clarifies optional context (`U-CONSENT-USECASE-001`).
- `DomainError.kt` changes built-in error string forms to type-only (`U-CORE-DOMAIN-ERROR-MODEL-001`).
- `Outcome.kt` documents explicit raw-cause access and inherits type-only error stringification (`U-CORE-OUTCOME-ERROR-CAUSE-001`).
- `DomainErrorPrivacyTest.kt` covers all ten built-in error types and their `Outcome.Error` wrappers.
- `FunctionalCatchingPrivacyTest.kt` updates the fixed `UnknownError.toString()` assertion (`U-CORE-FUNCTIONAL-CATCHING-001`).
- `MainActivityForegroundOwnerLifecycleTest.kt` verifies Activity `onStop` cancels a foreground session owner while preserving an admitted authenticator owner (`U-APP-FOREGROUND-SESSION-001`). Its exact-candidate instrumentation report is linked in the response template.

The raw `cause` property and explicit `exceptionOrNull()` / `getOrThrow()` APIs still expose caller-controlled throwable details. Review whether type-only stringification adequately addresses implicit disclosure, and separately assess whether the explicit cause APIs should remain unresolved or be accepted with stated limits.

## Exact capture and comparison

- Capture: `b76b4403-79e7-4523-8cb9-e3eb2fed0d7c`, API 35 AOSP ATD (`emulator-5554`), collection `Complete`, tests `Passed`.
- Suite totals: 1955 tests; 1950 passed; 5 skipped; 0 failed; 0 errors across 308 suite records.
- Repository aggregate: **Repository Aggregate**: Instructions: 107123 covered / 49508 missed; Branches: 6332 covered / 3655 missed.
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6`, tree `324b3a72d6701e425d8b827b458e393de64abfd4`.
- Target: protected main `f1fd56baf8641cea99edc7fafa8725fdda21044c`. Comparison uses the owner-reviewed AGP 9.5.1 transformed target at tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`; it is not represented as an unmodified main build.
- Canonical decision: `TransformedTargetComparisonOnly`; collection, tests, floors, baseline compatibility and regression passed. Publication is Pending, integration Unverified, and `promotion_eligible=false`.
- Removed-module treatment: `:core:bluetooth` is `RemovedFromCandidate`, with proof bound to exact candidate/target identities and the published target inventory; target counters are preserved.
- Known warning: post-workload cleanup reported `run-as: unknown package: com.chimali.fido2.test`; cleanup remains Unverified.

## Effective prior review and limitations

The latest effective independent response for candidate `237200aa` is `prior-review/focused-addendum/t168-independent-review-response-completed-addendum.csv`: 196 Accepted with limitations and 152 Unresolved across 348 rows; overall disposition Pending. The prior 988b9fe packet and response remain preserved and are superseded for current source review. This packet does not close every unresolved row with direct runtime or heap evidence. Clipboard process termination, production signing/R8, hosted integration, Bluetooth HID, OEM/provider destinations, force-stop behavior and physical erasure limitations remain unresolved as stated in earlier reviews. T168 stays open.

## Verification

From the repository root, run:

```powershell
python specs/065-security-secret-cleanup/evidence/t168-candidate-0de1089-20261207/verify-packet.py
```

The verifier checks packet and run hashes, exact candidate/run/harness/target identities, comparison-only decision, removed-module proof, source inventory and test/report crosswalks, plus blank reviewer-owned fields. It does not establish reviewer independence, publication authorization, integration acceptance or release readiness.
