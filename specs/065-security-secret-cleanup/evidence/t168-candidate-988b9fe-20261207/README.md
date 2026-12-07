# T168 candidate refresh review packet — 988b9fe

## Review requested

Please independently review exact candidate `988b9fe032a6768fef5ac8927bd9c252ef607290` (tree `c7637c4cf8b6385edd2fce60ede0bab5e2f76ebd`), captured in run `0bb58303-324b-4ef6-92af-4e2a52ccf4ee`. This packet supersedes the unreviewed 87c candidate packet for current code review; it does not alter or replace the sealed 87c or 237 packets. Review the 348-row template against the effective 237200aa response and reassess the five affected usage IDs. Carry forward the 343 unchanged row dispositions only after confirming their evidence remains applicable. Do not treat this as integration, publication, or release approval.

## Candidate changes since the independently reviewed 237200aa source

The source/test delta is listed and hash-bound in `candidate-source-delta.json` and `candidate-source-delta.patch`. It covers six paths and five usage IDs:

- `user_preferences.proto` adds Bluetooth fields 9 and 10 (`U-PREF-PROTO-SEED-001`).
- `GetUserConsentUseCase.kt` clarifies optional context (`U-CONSENT-USECASE-001`).
- `DomainError.kt` changes built-in error string forms to type-only (`U-CORE-DOMAIN-ERROR-MODEL-001`).
- `Outcome.kt` documents explicit raw-cause access and inherits type-only error stringification (`U-CORE-OUTCOME-ERROR-CAUSE-001`).
- `DomainErrorPrivacyTest.kt` covers all ten built-in error types and their `Outcome.Error` wrappers.
- `FunctionalCatchingPrivacyTest.kt` updates the fixed `UnknownError.toString()` assertion (`U-CORE-FUNCTIONAL-CATCHING-001`).

The raw `cause` property and explicit `exceptionOrNull()` / `getOrThrow()` APIs still expose caller-controlled throwable details. Review whether the stringification fix is adequate for the domain-model row and whether the remaining explicit cause APIs should remain unresolved or be accepted with stated limits. The two prior 87c-only changes (`U-PREF-PROTO-SEED-001`, `U-CONSENT-USECASE-001`) have not yet received candidate-specific independent review.

## Exact capture and comparison

- Capture: `0bb58303-324b-4ef6-92af-4e2a52ccf4ee`, API 35 AOSP ATD (`emulator-5554`), collection Complete, tests Passed.
- Suite totals from the manifest: 1954 tests; 1949 passed; 5 skipped; 0 failed; 0 errors across 307 suite records.
- Repository aggregate: **Repository Aggregate**: Instructions: 107123 covered / 49508 missed; Branches: 6332 covered / 3655 missed.
- Trusted harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6`, tree `324b3a72d6701e425d8b827b458e393de64abfd4`.
- Target: protected main `f1fd56baf8641cea99edc7fafa8725fdda21044c`; comparison uses the owner-reviewed AGP 9.5.1 transformed target at tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`, not an unmodified main build.
- Canonical decision: TransformedTargetComparisonOnly; collection, tests, floors, compatibility and regression passed. Publication is Pending, integration Unverified, and `promotion_eligible=false`.
- Removed-module treatment: `:core:bluetooth` is `RemovedFromCandidate`, with proof bound to candidate/target and original target counters retained.
- Known warning: post-workload cleanup reported `run-as: unknown package: com.chimali.fido2.test`; cleanup remains Unverified.

## Effective prior review and known limits

The latest effective independent response for candidate `237200aa` is `prior-review/focused-addendum/t168-independent-review-response-completed-addendum.csv`: 196 Accepted with limitations and 152 Unresolved across 348 rows. Its overall disposition is Pending. The 87c packet's response template remained blank and is superseded by this exact-candidate packet for the refreshed source; its evidence and prior-review copy remain preserved. This packet still does not cover every unresolved row with direct runtime or heap evidence. Clipboard process termination, production signing/R8, hosted integration, Bluetooth HID, OEM/provider destinations, force-stop behavior and physical erasure limitations remain unresolved as stated in the prior review. T168 stays open.

## Verification

Run from the repository root:

```powershell
python specs/065-security-secret-cleanup/evidence/t168-candidate-988b9fe-20261207/verify-packet.py
```

The verifier checks packet and run hashes, exact candidate/run/harness/target identities, the transformed-target decision, removed-module proof, source inventory and test/report crosswalks, plus blank reviewer-owned fields. It does not establish reviewer independence, publication authorization, integration acceptance or release readiness.
