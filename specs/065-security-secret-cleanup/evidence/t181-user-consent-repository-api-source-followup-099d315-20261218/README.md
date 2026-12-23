# T181 consent repository API source follow-up — 099d315

## Finding being corrected

Historical review materials for `U-FIDO-USER-CONSENT-REPOSITORY-API-001` describe the API as having no production callsite. That statement is candidate-specific and must not be carried forward to this candidate: `UserVerificationServiceImpl` calls `recordConsent`, `getAllConsentRecords`, and `getConsentRecordsByRpId` in the checked-in source at `099d315f36e85ce55b224a3b1ffa3fe527c065b9`. This packet does not revise the historical candidate record.

## Candidate and bindings

- Commit: `099d315f36e85ce55b224a3b1ffa3fe527c065b9`
- Tree: `5c0af14c44650e96a485fffaed195b3f8bb08163`
- Parent: `67d2e5a5715bb80428eff323efe4e35eacfb5057`
- Register row: T181 `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-API-001`
- Seven exact source snapshots are bound by `source-bindings.csv` and the packet manifest.

## Source facts

- The service records consent and queries by RP ID or all records.
- The repository implementation projects SQLDelight rows into independently constructed `UserConsentRecord` objects, erases DAO-owned RP byte/index buffers in `finally`, and erases partially projected records when a later projection fails.
- The DAO documents borrowed input fields and clears operation-owned byte/token buffers.
- Existing host test sources cover repository projection, malformed UTF-8, partial-batch projection failure, SQLDelight persistence/deletion, service cancellation, transfer, collector failure, and result limits.

## Evidence boundary

This is a source and test-source audit only. No Gradle test execution, JUnit report, device run, heap capture, APK binding, or production/release claim is included. The presence of test source does not prove it passed at this candidate. Reviewers should keep the disposition unresolved if candidate-bound execution or heap/runtime evidence is required.

## Requested decision

Please assess whether the current production callsite and repository/service ownership code invalidate the prior “no production callsite” rationale for this exact candidate; assess whether the interface's ownership contract is adequately documented; and state the minimum remaining candidate-bound execution/runtime/heap evidence for a T181 disposition. Keep T188 and historical candidates separate.
