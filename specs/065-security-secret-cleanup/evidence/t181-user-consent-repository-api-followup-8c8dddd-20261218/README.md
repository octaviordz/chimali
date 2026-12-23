# T181 consent repository API ownership follow-up — 8c8dddd

## Candidate

- Commit: `8c8dddd564f032ef61031989234a6e0c58d6c09c`
- Tree: `391f12006850df34403c5d6e980af4f2251a96dc`
- Parent: `099d315f36e85ce55b224a3b1ffa3fe527c065b9`
- Register row: T181 `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-API-001`

## Change

The interface now states its ownership contract: `recordConsent` borrows the caller's record; each query emission transfers independently owned `UserConsentRecord` values to the collector; callers erase records after use; implementations erase projected records that were not transferred. Tests assert the input owner remains intact on successful and failed persistence and that erasing one returned query record does not erase a different emission's owner.

This follow-up also establishes current-source reachability: `UserVerificationServiceImpl` invokes `recordConsent`, `getAllConsentRecords`, and `getConsentRecordsByRpId`. The historical “no production callsite” record remains unchanged for its original candidate.

## Validation

At the exact committed candidate, `:feature:fido2:testAndroidHostTest --tests com.chimali.fido2.data.repository.UserConsentRepositoryImplTest` passed **9 tests, 0 failures, 0 errors, 0 skipped**. The retained XML identifies all nine test cases, including the new ownership cases. The normal commit hook also passed repository Ktlint, Detekt, release lint, debug/release manifest checks, merged security policy checks, compile-all, and KMP Android host tests. Hosted integration remains unverified.

## Worktree/build limitations

The checkout contained unrelated changes during the host-test run. `workspace-status-feature-fido2.txt` records the feature-module status; the tracked delta to `Fido2DatabaseCleanup.kt` is preserved separately. Two untracked `androidDeviceTest` sources were present, but the selected `androidHostTest` task does not compile that source set. This is not represented as a pristine-checkout build. Source snapshots in this packet match the candidate's Git blobs. No device, heap, APK, provider/native, production R8/signing, release, or hosted-integration evidence is claimed.

## Requested review

Please issue separate T181 technical and T207 evidence-mapping decisions for this exact candidate and row. Assess whether the interface contract and passing owner tests adequately support a bounded API ownership disposition, and state remaining limits. Keep T188 and previous candidates separate.
