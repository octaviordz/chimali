# T189 remediation patch review (pre-build)

This packet requests an independent review of the source remediation for the two T188 rejected findings. It is a patch review only. It is not a refreshed candidate, and it must not be accepted as candidate-bound test evidence or release approval.

## Baseline and change identity
- Baseline commit: `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`
- Baseline tree: `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`
- Working changes: uncommitted source changes. Review exact snapshots under `source-snapshot/`.
- T188 source findings: `USAGE-U-FIDO-LEGACY-REPOSITORY-IMPL-OWNER-001` and `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-IMPL-001` in the preserved response at `evidence/t188-independent-review-response-c90dcff6-20261214/`.

## Proposed remediation
1. Replace the no-op consent repository with SQLDelight DAO-backed insert, filtered/recent read, and RP-delete operations. Convert rows into domain owners and erase temporary RP byte/character buffers.
2. Make `UserVerificationServiceImpl.recordUserConsent` delegate to persistence and return a generic database error on storage failure, so registration cannot report success when consent persistence fails. Query methods now use the repository.
3. Replace `Fido2RepositoryImpl`'s fabricated `mock-credential-id` success with an explicit validation error. The legacy API lacks a complete MakeCredential request; it must not claim registration. The normal `makeCredential` use case remains the real registration path.
4. Add focused host tests for DAO delegation, row projection/erasure, consent failure propagation, and rejection of fabricated legacy registration.

## Review questions
- Does this remove the two confirmed false-success behaviors without weakening the actual MakeCredential flow?
- Is the existing DAO schema/mapping appropriate for consent retention and RP lookup? Are any plaintext or ownership risks introduced by the mapping?
- Does `getRecentConsentRecords` correctly honor limits and transfer/erase record owners on cancellation or downstream failure?
- Is returning a typed validation error from the legacy endpoint the right fail-closed contract, or should the endpoint be removed/deprecated differently?
- Do the tests cover persistence success/failure and verify no fabricated credential is returned?
- State any remaining concern as unresolved and specify the needed evidence.

## Validation status and limits
Build/tests are not yet verified. The wrapper initially failed opening its distribution lock under `D:\packages\gradle`. Using the extracted Gradle 9.6 distribution and a task-local Gradle home bypassed that lock, but the project then failed resolving `org.gradle.toolchains.foojay-resolver-convention:1.0.0` because network access is unavailable. The project's `gradle/gradle-daemon-jvm.properties` pins JetBrains JDK 21; local Android Studio JBR is 25. A temporary local edit to that properties file was restored byte-for-byte; its current SHA-256 is recorded in the session evidence. No passing compile or test result is claimed.

Review these snapshots as source only. Do not issue final T188 row acceptance yet. After build/test validation and a refreshed exact candidate capture, provide a separate candidate-bound reassessment with the six reviewer fields for both affected rows, plus a response manifest. Keep T188 decisions separate from R4 and do not grant release or production acceptance.
