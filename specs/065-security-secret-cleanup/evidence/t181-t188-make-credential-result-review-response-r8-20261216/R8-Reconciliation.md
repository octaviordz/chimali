# T181/T188/T207 additive reviewer reconciliation — R8 | 2026-12-16

## T236 reviewer response verification

- Reviewer: T. A., independent security reviewer; owner’s previously recorded cross-session independence attestation applies. The response itself records this dependency and says to fall back to supplemental status if that attestation excludes this candidate.
- Candidate: `266def6be7a1f282a2e6343c93b9c1fbfc8b1982`, tree `a2369b7443c6e3cc43c2e6e26d56372637eec62b`, parent `0be6f33caa257dce4947f9464c13d3e8f3302b5b`.
- Packet ZIP SHA-256: `353b48335995e8025d869487d69ca0a3d3f54cf0bfe477890b06faaa1deea713`; bundled verifier SHA-256: `6893f7477d510fb5132dff49b39b2587306bbb8f2c4df5f7c6691d69fba6623f`.
- Packet verifier rerun passed: 13 packet hashes; candidate/tree/parent; seven candidate-bound Git snapshots; JUnit 2 passed, zero failures/errors/skips. This verifies retained report and source provenance; it is not a fresh Gradle rerun.
- Canonical `T236-TA.txt` SHA-256 matches reviewer-provided `81eeef78a5a7e2acdefe3cbcb11bdaa03486dcf1841126988448b165597f6a33`. The incoming full narrative is preserved byte-for-byte separately.

## Separate row decisions

- T181 `USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001`: **Accepted with limitations**, exact candidate above.
- T188 `USAGE-U-FIDO-MAKE-CREDENTIAL-RESULT-OWNER-001`: **Accepted with limitations**, separately recorded for the same candidate.
- T207 unique-union row: **Accepted with limitations**, counted once. This consolidates the two task-specific decisions for the ledger; it is not an additional independent decision.
- Earlier candidate-specific dispositions and R7 source ledgers remain unchanged and preserved. The new R8 CSV is additive.
- Effective additive ledger views are materialized as `t181-83-row-current-view-r8.csv`, `t188-96-row-current-view-r8.csv`, and `t207-136id-ledger-r8.csv`. The reconciliation verifier checks row order, all historical columns, unaffected rows, exact candidate binding, and recomputed counts against R7. `reconcile_r8.py` deterministically regenerates these views from the sealed R7 inputs.

## Effective counts

| Register | Accepted with limitations | Unresolved | Rejected | Total |
|---|---:|---:|---:|---:|
| T181 | 54 | 29 | 0 | 83 |
| T188 | 51 | 45 | 0 | 96 |
| T207 unique ID union | 89 | 47 | 0 | 136 |

## Advisory coverage assessment (non-blocking)

A. **Combined partial-copy + result cleanup:** not directly covered by one composition test. `MakeCredentialResultOwnershipTest` injects failure at the guarded callback boundary; `PasskeyCredentialCopyOwnershipTest` separately covers staged-copy failure positions and staged-owner cleanup. The component evidence exists, but no single test composes both paths.

B. **Populated optional attestation buffers:** the reviewed failure test uses `createSelfAttested`, whose optional `attCert`, statement `authData`, and `x5c` buffers are absent. `AttestationObject` source has conditional cleanup for these buffers, and other model tests exercise construction/validation, but the reviewed result-copy failure does not assert cleanup of populated optional buffers.

C. **Unexpected non-cancellation copy exception lifecycle:** no `RegistrationPromptViewModel` host test was found that injects a non-cancellation UI-copy exception and observes both transport deferred and UI/request state. Source inspection shows completion handling distinguishes cancellation from other completion, but no candidate-bound lifecycle assertion was found. This remains a non-blocking assurance question; the reviewer asserts no confirmed lifecycle defect.

These advisories do not gate T236’s bounded row decisions and do not create new mandatory tasks.

## Scope and status

T236 is complete for its stated purpose: both requested exact-candidate reviewer decisions have been received, verified, and recorded separately. T181, T188, and T207 remain open under their broader criteria and unresolved rows. No device, heap/provider/native/OS, production/R8/signing, hosted integration, publication, promotion, release, or comprehensive registration-lifecycle acceptance is granted.
