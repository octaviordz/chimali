# T168 candidate refresh review packet — 87c1a6f

## Review requested

Please review the exact candidate `87c1a6ff05b2e36e96e9e25e8cda811dcb84f245` (tree `6cfb826e5141ea7ea48cbf1e1ea64240af5e1ff3`). This is a candidate-specific refresh after the reviewed candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` (tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`). It requests explicit carry-forward or revision of prior row dispositions and reassessment of the two changed source rows. It does not request integration or release approval.

## Candidate delta

The source delta from `237200aa` contains only:

1. `core/common/src/main/proto/user_preferences.proto` — adds Bluetooth preference fields 9 and 10. Reassess `U-PREF-PROTO-SEED-001` for schema compatibility and its stated persistence/security limits.
2. `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCase.kt` — comment-only clarification that optional consent request context has no purpose or retention policy. Reassess `U-CONSENT-USECASE-001` for whether the clarification matches implementation and prior evidence.

The exact old/new SHA-256 values, usage IDs, and patch are in `candidate-source-delta.json` and `candidate-source-delta.patch`. The candidate inventory contains 731 source files and 637 usage records, bound to the candidate commit and tree. The 348-row response template has all reviewer-owned columns blank.

## Exact candidate capture and comparison

- Capture run: `97621d98-3a6e-40e0-a628-02910f56f96a`, API 35 AOSP ATD.
- Collection: complete; 306 suites; 1,948 passed, 5 skipped, 0 failed, 0 errors.
- Repository instruction coverage: 68.385% (107,094 covered / 49,511 missed).
- Trusted harness: commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6`, tree `324b3a72d6701e425d8b827b458e393de64abfd4`.
- Target: protected `main` commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, original tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; comparison uses the owner-reviewed AGP 9.5.1 transformed target at tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`.
- Canonical decision: `TransformedTargetComparisonOnly`; collection, tests, floors, compatibility, regression, and comparison passed. Publication is Pending, integration is Unverified, and `promotion_eligible` is false.
- `:core:bluetooth` is explicitly `RemovedFromCandidate`; the bundled proof binds candidate and target identities and retains the original target counters (365 instructions, 21 branches).

The copied run bundle retains a post-workload warning, `run-as: unknown package: com.chimali.fido2.test`; cleanup of that test package remains Unverified. The transformed-target comparison is not an unmodified-main baseline comparison and is not integration or release evidence.

## Prior review and disposition

The latest prior candidate review is preserved in `prior-review/`, including the initial full response and its focused addendum. The latest effective 348-row response is `prior-review/focused-addendum/t168-independent-review-response-completed-addendum.csv` (196 Accepted with limitations / 152 Unresolved); the earlier 176/172 response is retained as `prior-review/t168-independent-review-response-initial-237200aa.csv`. The source packet and 237200aa candidate evidence remain at `evidence/t168-candidate-237200a-20261207/review-packet/`; use that sealed packet as the prior-evidence reference and run its verifier if reassessing carry-forward. That review completed 348 rows with 196 “Accepted with limitations” and 152 “Unresolved”; its overall disposition remains Pending and T168 remains open. Those dispositions do not automatically transfer to `87c1a6f`. Please explicitly state whether the 346 unchanged rows carry forward, and reassess both changed rows. If a prior disposition no longer applies, identify the row and explain why.

## Remaining limits

This candidate comparison does not close T168. Outstanding limitations include the unresolved reviewer rows, production signing/R8, live Bluetooth HID ceremony, ordinary process-termination clipboard retention, force-stop cleanup, OEM/runtime and iOS breadth, heap matches of unknown origin, physical/native/provider/WAL erasure, hosted integration, and publication/release acceptance. See the prior findings and exact capture artifacts for details.

## Packet verification

From the repository root, run:

```powershell
python specs/065-security-secret-cleanup/evidence/t168-candidate-87c1a6f-20261207/verify-packet.py
```

This checks the exhaustive packet checksum manifest, all captured run artifact hashes, exact source commit/tree bindings, the transformed-target comparison decision, the removed-module proof identity, the 731-file source inventory, report/source mappings, and that reviewer response cells are blank. It does not verify external authorization, independently review claims, or turn a comparison-only decision into promotion eligibility.
