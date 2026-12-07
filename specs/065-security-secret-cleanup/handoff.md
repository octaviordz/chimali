# Handoff — Feature 065 Secret Cleanup

## T168 remediation checkpoint — 2026-11-30

Implementation continuation is isolated in `D:\temp\chimali-sec065-remediation-ebbfcd`, branch `codex/sec065-t168-remediation`, based on `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47`. The assessed candidate `00dfb94b8cbf41214b93302b99f5924e2cc34a38` and its evidence were not modified. The remediation worktree has uncommitted source/test changes; do not remove it or commit without first preserving/reviewing those changes. The owner intends to commit manually.

### Changes made

- Moved assertion extension construction into `GetAssertionUseCase`, before signing, and removed the post-signature authData mutation in `Ctap2GetAssertionHandler`. Added a real P-256 signature assertion proving the returned authData plus clientDataHash verifies and that mutating the returned ED flag invalidates the signature.
- Retained ownership of base authenticator data while extension encoding is in progress so exceptions before signing still clear it. Added a regression test that injects an extension-encoder failure and asserts the captured base authData is zeroed and neither signing nor counter update occurs.
- Aligned `ClipboardObserverIsolationTest` with the observer's always-present `sensitiveFlag` JSON key, accepting only JSON null or Boolean.
- Hardened destructive credential batch cleanup for a hydrated credential not yet admitted to the owning list and delayed the transfer flag until the success wrapper exists. Hardened `Fido2CryptoService` output transfer so a wrapper-allocation failure leaves the local array available for cleanup.
- Removed the Bluetooth `SecurityException` from logger and returned error cause on `getProfileProxy` permission failure; added a synthetic marker test.
- Corrected the credential-list benchmark target and made Passkeys navigation / scrollable-list assertions mandatory. Registered it in a separate `:macrobenchmark` `com.android.test` module targeting an isolated, non-debuggable, profileable `com.chimali.benchmark` app variant; `:macrobenchmark:assembleBenchmark` and `:app:assembleBenchmark` both pass. At the time of the initial checkpoint, a physical performance run was still unverified; the later API 29 Mi A2 run and its limits are recorded in “T168 implementation continuation” below. See the official [Macrobenchmark setup and run guidance](https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview).
- Prevented unsupported CTAP `hmac-secret` output from being produced: Chimali does not implement CTAP key agreement, salt authentication, and encrypted output. The extension is no longer advertised by `GetInfo`, and the output provider now fails closed until that protocol is implemented. Its test checks no output is produced, and the GetInfo test now inspects the actual production response builder rather than a copied fixture.
- Removed the obsolete HMAC/PRF processor dependencies and post-processing path from `Ctap2GetAssertionHandler`. It now serializes the authenticator data already returned by `GetAssertionUseCase`; regression coverage confirms an unsupported extension request does not cause the handler to append data after signing.
- Added JUnit parameterized display-name templates to the overlapping HID callback, incoming-report and authentication cases so regenerated XML includes the source method name and case arguments instead of ambiguous argument-only labels.
- Fixed the Vault delete transition to copy its owned title/payload buffers, with regression coverage for aliasing and clearing prior state. The focused `:core:domain:testAndroidHostTest --tests '*VaultDeciderTest*'` run passed.
- Added source-specific implementation-author rationale proposals for all 38 repeated-rationale occurrences after verifying content digests against candidate `e70363d9` (38/38 match) and confirming all 38 source Git blobs are byte-identical at reviewed candidate `00dfb94` (38/38). The register identifies 23 crosswalk-linked rows; proposals require independent reviewer acceptance before becoming corrected canonical rationales. No historical inventory or review-owned file was rewritten.

### Validation in this worktree

- FIDO assertion-focused host tests: **51 passed, 0 failed/skipped** (`Ctap2GetAssertionHandlerTest`, `GetAssertionUseCaseTest`, `GetAssertionCandidateOwnershipTest`, `GetAssertionCredentialMatchingTest`).
- Cleanup / crypto / Bluetooth host tests: **24 passed, 0 failed/skipped** (`CredentialRepositoryDestructiveBatchTest`, `Fido2CryptoServiceTest`, `BluetoothHidDeviceWrapperPermissionFailureTest`).
- On the physical Mi A2/API 29, the filtered `ClipboardObserverIsolationTest` passed (**1 test**). The test was run with a controller-provisioned synthetic token. Afterward, the observer independently classified the synthetic clip as `absent`; its cleanup outcome was `skipped-replaced-or-absent`, so no clear request is claimed. Both disposable audit packages were uninstalled. No clipboard text or real credential was used.
- The unfiltered app instrumentation run against the `clipboardAudit` target fails `StartupTest` because `ClipboardAuditApplication` intentionally installs only the clipboard module and does not provide production `DataStore<UserPreferences>`. This is a variant mismatch: `clipboardAudit` is the isolated observer target, while production-graph tests must run on `shrunkDebug`. The direct filtered clipboard observer run with its synthetic host token passed as described above. The production `VaultPasskeyWiringTest` was rerun explicitly on the physical Mi A2/API 29 with `-PchimaliTestBuildType=shrunkDebug`; all **3 tests passed**, including both module orders and synthetic vault/passkey persistence with teardown cleanup. Do not interpret the audit-variant `StartupTest` failure as production startup evidence.
- `git -c core.whitespace=cr-at-eol diff --check` passed at this checkpoint.
- After the CTAP capability, parameterized-name and actual-GetInfo-builder fixture changes, combined FIDO and domain host validation passed (`:feature:fido2:testAndroidHost :core:domain:testAndroidHostTest`). The FIDO suite recorded **1,377 tests across 177 XML reports, 0 failures, 0 errors, 0 skips** at that checkpoint. In those regenerated local reports, the previously colliding labels in the three affected test classes are now distinct; one duplicate remains in unrelated `AuditTimestampMappingTest`. These are local working-tree results, not evidence bound to candidate `00dfb94` or a refreshed candidate. `git -c core.whitespace=cr-at-eol diff --check` passes with the current edits.
- After removal of the obsolete CTAP handler dependencies and related test setup, the same combined host validation passed again. No Android instrumentation or physical-device run was performed for this remediation checkpoint.
- Forced compilation of the Android device-test source set also passed (`:feature:fido2:compileAndroidDeviceTest --rerun-tasks`). This is compile-only; it does not execute device tests or create candidate-bound runtime evidence.
- After the extension-encoding exceptional-cleanup regression was added, `:feature:fido2:testAndroidHost --tests '*GetAssertionUseCaseTest*'` passed (**26 tests, 0 failures/errors/skips**). Whitespace validation passed after the source and handoff updates.
- Re-ran combined FIDO and domain host validation after that change: **1,483 tests across 201 XML reports, 0 failures, 0 errors, 0 skips** (FIDO 1,378 / 177; domain 105 / 24). These are working-tree results, not candidate-bound evidence. `git -c core.whitespace=cr-at-eol diff --check` passes.

### Open work / disposition

- T168 remains unchecked and must not be represented as complete. The latest reviewer disposition remains **Do not approve**: 4 accepted with limitations, 343 unresolved; independent-review independence is not attested. Do not edit the reviewer-owned response or overwrite historical candidate pins.
- Current fixes are uncommitted in the D: remediation worktree. No refreshed candidate, refreshed T161/T168 evidence package, independent review, or owner release decision exists for these changes. The user intends to commit manually; do not commit, amend historical evidence, or move candidate identity labels.
- CTAP hmac-secret is now disabled and unadvertised. Re-enabling it requires complete protocol implementation and interoperability validation; the present patch does not establish WebAuthn PRF/hmac-secret support.
- Still unresolved: inventory rationale correction is proposed for all 38 files but requires refreshed canonical inventory and independent review; the six parameterized-test rows require candidate-bound reassessment; runtime/heap assertions and applicable evidence, clipboard lifecycle limits, and candidate-bound independent review remain open. Preserve these until remediated, justified or reviewed.
- No fresh candidate was captured; these local changes cannot inherit candidate `00dfb94` review/evidence. A fresh exact candidate, refreshed evidence, independent review, record reconciliation and owner release decision remain future gates.
- The clipboard broad device suite still has the Koin startup failure described above; it has not been rerun as part of the later T168 continuation. The macrobenchmark connected run was subsequently completed on the physical Mi A2/API 29; see “T168 implementation continuation” below for its result and limits. The diagnostic runner is not authorized and remains disabled.

## Current checkpoint — 2026-11-30

This checkpoint supersedes the older T123 status and paths below, which are retained as historical context. Resume in `D:\octav\source\repos\Chimali`; at this checkpoint the branch is `lab/or/chimali`, HEAD is `00dfb94b8cbf41214b93302b99f5924e2cc34a38` and its tree is `1ff8840a2709104eae2eb42a68e91d25304881c3`. The user intends to commit manually; recheck HEAD and the index after that commit. The commit records subsequent evidence and tooling changes, and does not retroactively change the identity of the candidate tested and reviewed.

### Status and evidence

- `tasks.md` has 164 of 165 tasks checked. T162–T166 are checked; T162 records the AGP 9.5.1 transformed-target comparison, with the retained candidate run `e31b3f82-e689-4a4e-b46b-60a48922bf1d` and its comparison-only and hosted limitations. See `evidence/regression.md` and `evidence/t162-retained-candidate-e31b3f82-20261130/README.md`. T123's older incompatible-baseline blocker below is historical; consult the current task entry and T162 evidence for the final disposition.
- T167 is checked with limitations. On the Mi A2/API 29, ordinary process termination and scheduled cleanup were observed; secure keyguard prevented independent post-wake observation, and TalkBack was not exercised. Both remain Unverified. See `evidence/t167-clipboard-candidate-00dfb94-20261130/README.md` and `evidence/clipboard-device.md`. The API 28 physical-device requirement was waived by the user in favor of the available Mi A2.
- **T168 remains unchecked.** The review response has 347 populated rows: 4 accepted with limitations and 343 unresolved. The overall disposition is **do not approve** and reviewer independence is not attested. See `evidence/t168-candidate-00dfb94-20261130/t168-independent-review-disposition.md`, `t168-independent-security-review-findings.md`, and the response CSV in that directory. The six files listed in `t168-independent-review-final-SHA256SUMS.txt` were verified against that manifest on 2026-11-30.
- The original T168 packet still says Pending; its original `SHA256SUMS.txt` pins the intake version, so its CSV hash no longer matches the reviewed CSV. The separate final manifest pins the review results. The disposition has a corrupted candidate field and findings reference, and literal `$hash`, `$ph`, and `$xh` placeholders. Preserve reviewer evidence and resolve these record defects transparently, including updated digest references, without silently rewriting historical pins or inventing reviewer attestation.

### Next session

1. Check current Git status, staged content and any manual commit. Preserve the user's work. The index contained approximately 6,968 staged files at this checkpoint; T168 also had staged and unstaged versions of some files, an `AD` preliminary findings file, and untracked final review and probe artifacts. A plain commit of the existing index would omit those unstaged/untracked updates and could include the staged preliminary version. Review and stage the intended content deliberately.
2. Reconcile the T168 review record, candidate identity, final manifest, evidence index and reviewer independence with the reviewer. Do not mark T168 complete while the 343 outcomes remain unresolved. Do not rerun `reconcile-t121-gap-report-links.ps1` over the reviewed response without first protecting it: the generator can overwrite generated artifacts and the review CSV must be preserved.
3. Investigate and remediate the findings in the reviewer report. Prioritize the CTAP hmac-secret signature observation: a focused test with mocked collaborators verified the signature against original authenticator data but not the modified returned data. Establish real-path reachability and impact; preserve the scoped limitations. Other findings include clipboard observer schema mismatch, exceptional ownership transfers, benchmark target, inventory rationales and Bluetooth exception propagation. Validate fixes and obtain new candidate-bound evidence and independent review as required.
4. Keep production signing/R8, live HID, platform/OEM, provider/native and heap limits explicit. Review `tasks.md`, the feature plan, and evidence before making release claims. Any subsequent candidate commit changes the tree identity and may require refreshed evidence; do not relabel the 00df evidence as evidence of a new tree.
5. The user asked for cleanup of temporary worktrees when work is complete and to use D: for large temporary/build files where practical. Inspect registrations and preserve changes before removing any worktree. Temporary duplicate T167 artifacts under `D:\temp\sec065-t167-mia2-20261130` were previously left in place after a cleanup command was blocked; the retained indexed evidence is in the spec directory. Check whether they are still needed before cleanup.

### Historical handoff — T123 coverage gate

**Updated:** 2026-11-28
**Status:** Paused at the user's request; T123 remains open and unchecked.
**Current objective:** Finish the applicable local coverage checks for the assessed candidate, retain exact candidate-bound evidence in evidence/regression.md, and keep hosted execution recorded as waived/Unverified. Do not claim T123 complete without a compatible accepted-baseline comparison and valid regression result.

## Current candidate and run

- Candidate checkout: D:\temp\chimali-sec065-candidate-70
- Branch / HEAD: codex/sec065-candidate-70 / 8e95571209878b93733339b7896a184ce2aa7523
- Candidate tree: 5e323b7ca7d71974a5942039732d24130ee86e45
- Target commit: f1fd56baf8641cea99edc7fafa8725fdda21044c
- API 35 emulator: emulator-5554 (Android ATD x86_64)
- Latest candidate bundle: D:\temp\sec065-t123-candidate-main-v1-20261127\4d9f5cb4-2399-4f47-abcf-00269e1778c4
- Latest candidate run: 4d9f5cb4-2399-4f47-abcf-00269e1778c4, captured 2026-11-28 00:10:41–00:17:24 UTC.
- Latest exact-main target run: 0f359071-fb0d-40b3-bb14-f1e77f9076dc in D:\temp\sec065-t123-target-main-v1-20261127.
- Latest continuation details and hashes: see the “Continuation checkpoint — 2026-11-28” section below.

Candidate collection completed; 296 suites / 1,892 tests passed, no failures/errors/skips. All configured Tier 1, Tier 2, and repository floors passed. Repository instructions were 106,088 covered / 50,464 missed (67.765%). The floor-only verifier reports its expected overall failure when a Candidate run has no comparison bundle.

## Baseline comparison and blocker

The trusted local index D:\octav\coverage-local-validation\baselines\current.json binds target/tree fa93a40... / 5c0ed87..., accepted run 0251dac6-c603-4de9-ad19-e0784460e8ec, bundle digest b02174bb....

Comparing the candidate to that exact accepted run returns **Incompatible**. Its measurement fingerprint and harness digests differ; compiler/host JVM inventories are incomplete; it contains an additional :core:bluetooth production and host-test module; and its routine exclusion records differ. The verifier also prints lower ratios for core-domain branches and core-data instructions/branches. These are not valid regression findings because compatibility failed.

A same-harness recapture of target fa93a40... was attempted in a temporary detached worktree, but failed before device preparation or tests: :core:bluetooth [src/main/kotlin] has no reviewed production variant in the candidate policy. No target bundle was produced. This is the immediate blocker: the target source inventory and candidate policy/harness do not agree, so a valid same-profile target comparison cannot be established by rerunning the current command.

Attempt details:

- Candidate harness: D:\temp\chimali-sec065-candidate-70 at f573d64...
- Temporary target worktree: D:\temp\chimali-t123-target-fa93-f573 (detached at fa93a40...; keep until the investigation is finished, then remove with git worktree remove and prune its registration).
- Failed target capture run: 9a20d6c9-a1ed-4859-978e-e13bb4102871; failure: unmapped :core:bluetooth [src/main/kotlin] production scope.
- Candidate floor-only decision: D:\temp\sec065-t123-f573d64e\assessment-floor-only\decision.json.
- Candidate vs accepted-index decision: D:\temp\sec065-t123-f573d64e\assessment-canonical-index\decision.json.
- A comparison against the older 064-current-main-comparison index was also tried; it was incompatible and is not authoritative for the current coverage-local-validation index.

Suggested path to closure is a trusted solution that gives both target and candidate the same reviewed module inventory, variant mapping, harness, measurement profile, and exclusion policy. Depending on the intended treatment of the deleted Bluetooth module, that may require a policy/harness amendment followed by fresh candidate and target captures, or a different exact assessed candidate. Do not patch the accepted index or treat an incompatible comparison as passing. Any new baseline refresh still requires the established review and promotion process. Hosted integration remains waived/UnVerified under the existing owner authorization.

## Artifact integrity

SHA-256 values for the completed candidate capture and verifier outputs:

| Artifact | SHA-256 |
|---|---|
| Candidate manifest.json | 2a6e1e0c045628215ec656d1f554b401f38635a18076939f6f2ea4b69c66e56b |
| Candidate inventory.json | 95fa95d75100679bb822368c7e91b76e2ff84f100243d45dd0bf685149b15fab |
| Candidate counters.json | b230974ce4efb0ce24099a2a8c1d76ba0a0f2656c2b7af6598ccfeb39a26d28e |
| Floor-only decision | 55c46f519c9a9e76a659f71fd60d8f5c53e039c696bcab8aba5ebdec09109fc4 |
| Comparison decision | 0328ede983901c53ca013b4442d8ce64b2973f26474cf4a79077f840b077d3fd |
| Accepted index file | c78b80a5f0d237c54fc1b84fba5fa2ba6d6912ad8f7346761d639d76fb1963a2 |

## Task checklist and workspace cautions

- T123: **unchecked**. Collection, tests, and floors are complete; compatible regression comparison and hosted integration disposition remain open/UnVerified.
- T121 and T122: remain unchecked where listed in tasks.md; do not infer their completion from T123 coverage evidence.
- Other task checkboxes already marked [X] in tasks.md are existing recorded completions. Do not mark unresolved work complete to make the handoff look finished.
- The main checkout D:\octav\source\repos\Chimali is on lab/or/chimali and contains a large staged Feature 065 change set. Preserve those staged changes; do not reset, clean, unstage, or commit unrelated work.
- The candidate-70 checkout is clean at the recorded commit. Keep it until T123 is either completed or deliberately handed off.
- The user’s standing request is to clean up worktrees after work is complete. Remove the temporary target worktree and any now-unused checkout only after evidence/review no longer depends on it.
- The separate codex/unvetted/* deletion-only branch cleanup request was previously audited with no deletion-only candidate found. Re-audit before deleting anything; no branch was removed.

## Existing governing instructions

Read specs/058-enforce-coverage-targets/plan.md before continuing. Preserve exact revision binding, complete required workloads, immutable evidence, compatibility checks, and the documented hosted-runner waiver. Synthetic/local coverage results do not establish hosted enforcement.


## Continuation update — 2026-11-27

The prior blocker saying the same-harness target could not be captured because :core:bluetooth was unmapped is superseded. An isolated harness branch now maps this historical module for comparison-only accounting and verifies its Git-proven deletion. The changed-path receipt is created before APK preparation, so both the preparatory and measured Gradle builds receive the same exact receipt.

Current isolated harness: D:\temp\chimali-t123-removed-module, branch codex/t123-removed-module-scope, HEAD b3a08aba03a4d55397a34740f29cd8323e305086. The working tree was clean after commit. Policy suite: 543 passed, 0 failed; repository local pre-commit checks passed.

Fresh exact-candidate run:
- Candidate f573d64e71396d08019965ea75256dd21d4b6e58 / tree baa7be5e885e651f37d584e145bf5c5879d32ce8.
- Run 26562380-c54f-430b-8abd-e4f0e2b0cb8b, complete; 1,892/1,892 passed across 296 suites; all floors passed; repository instruction coverage 67.765%.
- Bundle: D:\temp\sec065-t123-candidate-refresh-20261127\26562380-c54f-430b-8abd-e4f0e2b0cb8b.

Fresh same-tree target run:
- Target/source fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2 / tree 5c0ed87b07424a3e572bc7328d1136caa2786280.
- Run 7ad17bee-2a70-4cdc-b63f-d01004119b8d, complete; 1,269/1,269 passed across 202 suites.
- Target refresh Failed current policy floors: :core:bluetooth 0%, :core:ui 0%, :feature:onboarding 16.417%, :feature:settings 0%. The verifier additionally records an empty changed-path-list argument error. No baseline promotion occurred.
- Bundle: D:\temp\sec065-t123-target-refresh-20261127\7ad17bee-2a70-4cdc-b63f-d01004119b8d.

The accepted index comparison remains Incompatible; no lower ratio is a valid regression claim. The fresh target/candidate pair also fails measurement compatibility because the target runtime profile contains three extra :core:bluetooth compiler/test task records, although device, toolchain version fields, policy, harness digests, and harness commit match. The policy currently hashes those per-task identities into its cross-scope fingerprint. A future reviewed harness correction would normalize the runtime fingerprint while preserving exact task inventory validation, then recapture both runs.

Even after that correction, the target refresh cannot be accepted until the owner resolves the four Tier 2 floor failures for this already-accepted historical target. Do not bypass floors or edit baselines/current.json to force acceptance. The hosted-runner waiver remains active and hosted execution is Unverified.

Full commands, results, decisions and SHA-256 values are in evidence/t123-matched-harness-api35-f573-20261127.md. The corresponding summary is appended to evidence/regression.md and evidence/index.md. T123 remains unchecked; T121 and T122 remain untouched and unchecked.

## Continuation checkpoint — 2026-11-28

The user asked to pause and hand this work to another session. This update records the latest completed local captures and the remaining T123 gate. Do not infer T123 completion from passing capture workloads or coverage floors.

### Completed in this continuation

- Captured the exact current protected `main` target `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` with the clean isolated harness `143a48102d96e3079d1f15f1c4ab9bc4b3d99602` on API 35 emulator `emulator-5554`.
- Trusted target-refresh verification is eligible: collection Complete, tests Passed, floors Passed. Owner review and publication were not performed.
- Captured candidate `8e95571209878b93733339b7896a184ce2aa7523` / tree as a Candidate bound to target `f1fd56b...`, using the same harness and device. Collection Complete; 297 suites / 1,900 test cases passed, with no failures, errors or skips; all policy floors passed. Repository instructions: 106,480 covered / 50,072 missed (68.016%).
- The candidate adds codec edge-case tests and mutable-state ownership tests and is a local descendant of current `main`. Candidate commit was created only in the isolated candidate checkout; no push or main-checkout commit was made.
- Resolved the live protected remote `swe/coverage-evidence` branch read-only. Its current accepted index is already bound to current `main` `f1fd56b...` / tree `3a41f6d...`, run `78f8ea3f-4c7a-4500-8079-4a315ee9ec7b`, bundle digest `d8f8613fe0e5df247ad7314f2eb1d94db95b677c31369598b7d5917fce450c64`. The local cache at `D:\octav\coverage-local-validation\baselines\current.json` is stale and still names `fa93a40...`; it was not changed. An isolated copy of the remote accepted index and immutable bundle was extracted under `D:\temp\sec065-t123-live-baseline-f1fd-20261128` and the bundle digest was verified.

### Exact fresh capture evidence

Target capture:

- Run `0f359071-fb0d-40b3-bb14-f1e77f9076dc`; bundle `D:\temp\sec065-t123-target-main-v1-20261127\0f359071-fb0d-40b3-bb14-f1e77f9076dc`.
- 219 suites / 1,347 tests passed; repository instructions 75,384 covered / 57,677 missed. Verifier decision: `D:\temp\sec065-t123-target-main-v1-20261127\assessments\0f359071-fb0d-40b3-bb14-f1e77f9076dc-target-refresh\decision.json`; `baseline_refresh_ready=true`, floors Passed.
- Bundle digest `1e1127fca1d666485f5e22f9974bd0bd1bea7a613560c87eb52b8f9830eb2ff6`; manifest SHA-256 `58b48c9d40d7439f7310e26f847117315d07320ea03b5d32d810cfdbb7e15203`; counters `27c96df63503adc6caeb1cd17f6ca61a1e74445c27cb4c2954ceedc02bf74953`; inventory `9b83d7169bd1992f42694857037444e949a17339ce10776641daaefbfb8a935c`; changed paths `4bd5433f5f04d8063963bcb40d0ce12c18b044bbc9519c0b991f3704d37455a8`; decision `D7EA8E0E6ED214CF81DFB1058FDAEC0660940B8DBDC4F9CA710077606112032B`.

Candidate capture:

- Run `4d9f5cb4-2399-4f47-abcf-00269e1778c4`; bundle `D:\temp\sec065-t123-candidate-main-v1-20261127\4d9f5cb4-2399-4f47-abcf-00269e1778c4`.
- Candidate `8e95571209878b93733339b7896a184ce2aa7523`, target `f1fd56b...`; 297 suites / 1,900 tests passed, no failures, errors or skips; floors Passed; repository instructions 106,480 / 50,072 = 68.016%.
- Bundle digest `b20f8eea020cb23a64ed2a9b0bfcc66d575f3cfb1f9034544f0553c1435737aa`; manifest `5351b0bbc0ccbbfc800220437371b4cb9adbc266457cd9a4e9c5a616fbbc306e`; counters `3e1db3044308a92182dadb24da7ac131806cada37443b87e26d4d30010383175`; inventory `95fa95d75100679bb822368c7e91b76e2ff84f100243d45dd0bf685149b15fab`; changed paths `a5abe515307cf34d913567129431ed4a009504f12e025c638c10a4edbb72642a`.
- Both fresh captures have measurement fingerprint `83f0f0889b74c74f2e715b8241aff871b46b0fd839d96e30f7d78ee589ad97a1` and harness `143a481...`.

### Remaining T123 gates and next steps

1. The candidate was verified against the live remote accepted index and exact accepted run. The verifier correctly reports Compatibility Incompatible because the accepted run uses the older measurement fingerprint `d242e5d...` and harness `b1a5461...`, while the fresh captures use fingerprint `83f0f0...` and harness `143a481...`. It also reports a `:core:security` branch ratio below its accepted value (65.122% vs 66.839%). Since the profiles are incompatible, the accepted-index decision is not a valid regression adjudication.
2. As a separate provisional exact-pair check, target run `0f359071...` and candidate run `4d9f5cb4...` do share fingerprint and harness. Applying the verifier's exact ratio rule shows `:core:security` branch coverage decreased from 66.839% to 65.122%; all other Tier 1 instruction/branch ratios were non-decreasing. All current floors pass. This strict regression must be understood/remediated before considering the candidate gate passed; do not present the provisional pair as an accepted-baseline decision.
3. The class-level deltas are in `:core:security`: `AesGcmEncryptedMetadataService` branch ratio 100% to 83.33%, and `Bip39MasterSeedGenerator` 73.33% to 69.53%. The latter's method `entropyToMnemonic` fell from 12/14 to 13/22 branches after new exception-safe buffer cleanup. Test the exceptional cleanup paths, including encryption initialization failure for AES-GCM and a deterministic phrase-construction failure after allocation for BIP39, without weakening coverage policy. The relevant sources/tests are in the candidate checkout `D:\temp\chimali-sec065-candidate-70`.
4. The fresh target run is eligible for same-tree profile refresh; the protected accepted index points at the same current `main` tree, so the earlier “index is stale vs main” blocker is resolved. The fresh run has not been owner-reviewed or published. After the code/coverage remediation and candidate recapture, have the repository owner review the exact target run through `tools/coverage/review-target-baseline-refresh.ps1`, then publish only through the guarded `publish.ps1 -RefreshAcceptedTarget` flow. Do not edit or replace `current.json` manually.
5. Re-capture the updated candidate against target `f1fd56b...` using the same pinned harness/device, resolve the protected remote accepted bundle, and run the trusted verifier with the now-aligned accepted index. Preserve all immutable run bundles and decisions.
6. Hosted integration remains waived/Unverified. Keep T123 unchecked until all locally applicable gates and the exact accepted-baseline comparison pass; record the waiver as Unverified. T121 and T122 are outside this continuation and must stay unchanged.

### Continue from these checkouts and preserve state

- Candidate checkout: `D:\temp\chimali-sec065-candidate-70`, branch `codex/sec065-candidate-70`, clean at `8e95571209878b93733339b7896a184ce2aa7523` when paused. Keep for test remediation.
- Trusted harness: `D:\temp\chimali-t123-removed-module`, branch `codex/t123-removed-module-scope`, commit `143a48102d96e3079d1f15f1c4ab9bc4b3d99602`, clean. Keep pinned and unchanged during candidate edits.
- Target checkout: `D:\temp\chimali-t123-target-f1fd`, detached at `f1fd56b...`, clean. Its capture is sealed; remove only when no longer useful and the run bundle remains intact.
- The main checkout `D:\octav\source\repos\Chimali` has extensive pre-existing staged Feature 065 changes. Preserve its index and working tree; do not reset, clean, stage, or commit unrelated changes. Only edit the handoff/evidence files as needed and keep T123 unchecked.
- Local accepted-index cache is stale at `D:\octav\coverage-local-validation\baselines\current.json`; live remote index is current and was copied for reference to `D:\temp\sec065-t123-live-baseline-f1fd-20261128`. Never treat the stale local index as live accepted state or mutate either index by hand.
- Temporary capture bundles and assessment files are under `D:\temp\sec065-t123-target-main-v1-20261127`, `D:\temp\sec065-t123-candidate-main-v1-20261127`, and `D:\temp\sec065-t123-live-baseline-f1fd-20261128`. Keep them through remediation/review. Clean up only task-created checkouts after T123 reaches a settled state; do not delete evidence bundles.

## Task status at handoff

- T123: **unchecked / incomplete**. Fresh current-main target and candidate captures completed, tests and floors passed, but candidate strict branch regression remains and accepted measurement profile needs owner-reviewed refresh before an authoritative compatible comparison.
- T121 / T122: **unchanged**; do not mark complete based on this work.

## Reboot checkpoint — 2026-11-28

The user requested another pause before rebooting. Work resumed after the prior checkpoint and made focused candidate edits, but the full candidate recapture has not started.

### Current candidate worktree state

- Checkout: `D:\temp\chimali-sec065-candidate-70`, branch `codex/sec065-candidate-70`, base commit `8e95571209878b93733339b7896a184ce2aa7523`.
- Three modified, uncommitted files (no staging or commit):
  - `core/security/src/androidMain/kotlin/com/chimali/core/security/impl/Bip39MasterSeedGenerator.kt`: added internal word-list loader and phrase allocator seams to exercise phrase-construction failure cleanup deterministically.
  - `core/security/src/androidHostTest/kotlin/com/chimali/core/security/impl/Bip39MasterSeedGeneratorTest.kt`: added a synthetic word-list failure after phrase allocation/partial copy and asserts the captured phrase array is zeroed.
  - `core/security/src/test/kotlin/com/chimali/core/security/impl/AesGcmEncryptedMetadataServiceTest.kt`: added an invalid AES key initialization failure case and asserts the allocated nonce is zeroed.
- Focused command passed: `:core:security:testAndroidHostTest :core:security:ktlintCheck` (Gradle 9.6.0, pinned cache at `D:\octav\source\repos\.worktrees\chimali\ofrenda\.tmp\coverage-target-gradle-home`). This includes the new tests.
- Default `git diff --check` flags the CRLF terminators on the added lines as trailing whitespace. Byte inspection confirmed the file and its tracked Git blob both use CRLF; this is not a line-ending mismatch. Verify with `git -c core.whitespace=cr-at-eol diff --check` (or an equivalent CRLF-aware check) before committing.
- `adb devices -l` showed API 35 emulator `emulator-5554` available at the checkpoint. Recheck after reboot.

### Resume steps

1. Re-open this handoff and inspect the candidate status/diff before changing anything. Preserve the three edits; no candidate commit was made.
2. Resolve the `git diff --check` line-ending issue while keeping the source diff limited to the intended edits; rerun focused tests/lint if that normalization changes source.
3. If the synthetic failure tests pass and the diff is clean, create a local candidate commit (the user previously authorized local freeze commits; no push). Then run the complete Feature 058 candidate capture against target `f1fd56baf8641cea99edc7fafa8725fdda21044c` using trusted harness commit `143a48102d96e3079d1f15f1c4ab9bc4b3d99602` and API 35 emulator `emulator-5554`.
4. Verify whether the `:core:security` branch ratio is now non-decreasing against the already sealed exact-main target run `0f359071-fb0d-40b3-bb14-f1e77f9076dc`. The prior exact-pair baseline was 66.839%; candidate was 65.122%. Keep the accepted remote index untouched until owner review and guarded refresh publication.
5. The exact current target capture remains refresh-eligible, and the protected remote index points to the same tree, but the owner review/publish flow was not run. Do not accept or publish a baseline refresh without explicit owner review of the exact target run.
6. Update this handoff after the recapture. Do not change `tasks.md` to mark T123 complete unless a compatible accepted-baseline decision passes; hosted integration remains waived/Unverified. Leave T121/T122 unchanged.

The previous exact captures, protected remote accepted-baseline copy, full hashes, and current branch/index cautions are documented in the preceding “Continuation checkpoint — 2026-11-28” section.

## Continuation checkpoint - candidate strict regression gate passed (2026-11-27)

Candidate-only BIP-39 cleanup refactor is frozen at `e70363d947cf8245d59dd750fe6294daf93f0a21` on `codex/sec065-candidate-70`; full local CI and pre-commit checks passed. Fresh capture `360623b6-ee54-4bfc-9f16-30d54583fb6e` completed with 1,902/1,902 tests across 297 suites and all configured coverage floors passed. Exact integer comparison to same-profile fresh target `0f359071-fb0d-40b3-bb14-f1e77f9076dc` is non-decreasing for instruction and branch coverage in every applicable Tier 1 module. Core security is now 273/408 branches (66.912%) vs target 258/386 (66.839%).

The trusted accepted-index decision remains Incompatible because the accepted run uses an older measurement fingerprint/harness. The exact-main target refresh is Eligible, but still needs owner review and guarded publication before canonical candidate verification can pass. New documents: `evidence/t123-coverage-candidate-e70363d9-run-360623b6-20261128.md` and `evidence/t123-target-baseline-refresh-review-packet-run-0f359071-20261128.md`. No index publication occurred; hosted integration remains waived/Unverified; T123 stays unchecked. Leave T121 and T122 unchanged.

## Authoritative resume status — 2026-11-28

This section supersedes the older T123 checkpoint text above where it conflicts with later evidence. The old checkpoint saying candidate changes were uncommitted and the `:core:security` branch regression remained unresolved is stale.

- Candidate worktree `D:\temp\chimali-sec065-candidate-70` is clean at `e70363d947cf8245d59dd750fe6294daf93f0a21` (`codex/sec065-candidate-70`). Its full local CI/pre-commit and focused security checks passed.
- Candidate capture `360623b6-ee54-4bfc-9f16-30d54583fb6e` completed 1,902/1,902 tests across 297 suites; all configured floors passed. Its exact integer Tier 1 instruction/branch comparison to fresh current-main target `0f359071-fb0d-40b3-bb14-f1e77f9076dc` is non-decreasing, including `:core:security` branches at 273/408 (66.912%) vs 258/386 (66.839%). The captured artifacts and hashes are in `evidence/t123-coverage-candidate-e70363d9-run-360623b6-20261128.md`.
- Harness checkout `D:\temp\chimali-t123-removed-module` is clean at `143a48102d96e3079d1f15f1c4ab9bc4b3d99602`; target checkout `D:\temp\chimali-t123-target-f1fd` is clean at `f1fd56baf8641cea99edc7fafa8725fdda21044c`.
- The accepted remote index still references the same protected-main tree but an older measurement fingerprint and harness. The fresh target run is eligible for same-tree refresh, but the review packet `evidence/t123-target-baseline-refresh-review-packet-run-0f359071-20261128.md` remains `Pending`. No accepted-index publication has occurred.
- Next gate: obtain and record the owner/reviewer disposition for that exact target-refresh packet. If accepted, use only the trusted `review-target-baseline-refresh.ps1` and guarded `publish.ps1 -RefreshAcceptedTarget` workflows, then rerun the canonical verifier against the refreshed live accepted index. Do not edit the index manually. If rejected or qualified, preserve that result and resolve according to the verifier; do not mark T123 complete on the provisional pair alone.
- Hosted integration remains waived/Unverified. T123 is still unchecked. T121 and T122 remain unchecked and outside this T123 continuation. The current Feature 065 task list therefore has exactly these three open tasks; no other task checkbox was changed in this resume.
- A separate T122 source carry-forward audit now compares all 56 production-source paths in the reviewed e4 matrix against candidate e703: all 56 are equivalent (55 unchanged blobs and the removed Bluetooth implementation absent in both). The candidate-70 API 35 direct-Logcat probe and exact source/test/build identity through e703 are retained in `evidence/t122-source-equivalence-and-candidate70-logcat-review-candidate-e70363d9-20261128.md`; this is supplemental evidence only and still needs reviewer disposition. T122 remains open for remaining runtime/emitter gates.
- T121's original 348-row historical gap register was cross-referenced against the reconciled candidate-e4 worklist. One row, `U-CORE-CREDENTIAL-ID-COMPARE-001`, now has candidate-e4 4/4 host evidence and independent Accept-with-limitation review, so 347 rows still explicitly require e4 outcome re-execution. The row's provider/native, production-signed, heap/process, and JCA/JIT limits remain open. See `evidence/t121-gap-register-crosswalk-candidate-e4-20261128.md`; T121 remains unchecked.
- Main checkout has extensive pre-existing staged Feature 065 changes. Preserve the index; do not stage or commit from it. Keep candidate/harness/target worktrees and sealed evidence bundles until T123 reaches a settled state, then clean only task-created checkouts that are no longer needed.

## Continuation checkpoint — 2026-11-28 (T121 e703 refresh packet ready)

- Current frozen candidate: `D:\temp\chimali-sec065-candidate-70`, commit `e70363d947cf8245d59dd750fe6294daf93f0a21`, tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`; checkout was clean during generation and verification.
- Candidate-e703 T121 sidecar: `evidence/candidate-e703-t121-inventory-refresh-20261128/`. Reviewer packet: `t121-independent-review-refresh-packet-candidate-e70363d9-20261128.md`.
- Refreshed sidecar inventory contains 732 files / 638 usages across 13 modules. Sixteen existing usage rows have source changes and all reviewer response fields are blank. 621 unchanged e4 source dispositions remain recorded but explicitly await independent candidate-e703 carry-forward confirmation. One new test usage, `U-CORE-VAULT-STATE-OWNERSHIP-TEST-001`, is pending review; new annotation marker file is assessed as no relevant usage. The 498-row blank-boundary subset is included. Twelve of the 16 changed-source rows overlap historical gaps; nine map to seven passing suites (40 cases), including six direct test-source classes and three production-source test links. A broader exact-class scan maps 25 of 347 unresolved gaps to 24 suites / 75 passing cases; 42 test-source rows have no matching XML and 280 production/non-test rows are not directly mapped. Full crosswalk and verification are in `t121-e703-historical-gap-test-execution-map.csv`, `verification-output.txt`, and `historical-gap-map-verification.txt` with its verifier script. These are execution mappings, not assertion/outcome closure.
- Structural verifier passed exact candidate commit/tree and clean status, module list, all source hashes, reciprocal links, unique ID parity, changed-row blank review fields, subset parity, and retained XML result 2/2. No product tests were run for this packet. XML is from existing candidate e703 coverage run `360623b6-ee54-4bfc-9f16-30d54583fb6e`.
- The source refresh is not semantic approval. The 347 unresolved historical e4 outcome gaps remain open, as do applicable provider/native, platform/OEM, heap/process, production-signed runtime and terminal-outcome gaps. T121 remains unchecked until reviewer dispositions and evidence follow-through.
- SHA-256 manifest: `evidence/candidate-e703-t121-inventory-refresh-20261128/SHA256SUMS.txt`. Structural output: `.../verification-output.txt`.
- T122 remains unchecked; candidate-e703 source equivalence is supplemental and awaits independent carry-forward review. T123 remains unchecked; exact-current-main target refresh packet for run `0f359071-fb0d-40b3-bb14-f1e77f9076dc` is still owner-pending. Do not publish a refreshed accepted coverage index without explicit review disposition.
- Main checkout has extensive staged Feature 065 changes. Preserve the index; do not stage, commit, reset, or clean task data from this checkout. Remove only task-created worktrees after corresponding evidence is settled.
## Continuation checkpoint — 2026-11-28 (T122 exact-candidate direct Logcat)

- Exact frozen candidate e703 (`e70363d947cf8245d59dd750fe6294daf93f0a21`, tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`) now has fresh API 35 AOSP emulator direct-Logcat evidence for `diagnosticDebug` and non-debuggable `diagnosticRelease`.
- Both `DirectFidoPerformanceLogcatPrivacyTest` runs passed 1/1. Debug observed fixed operation/timing and disconnect records; release suppressed those direct records; raw/Base64/hex synthetic packet markers were absent. No user data used.
- Built with Gradle 9.6.0 and its D:-hosted JDK 21 daemon. Four isolated test package IDs were uninstalled after use and confirmed absent. Candidate checkout remains clean.
- Full details, APK/source SHA-256 values, build and instrumentation outputs: `evidence/candidate-e703-t122-direct-logcat-api35-20261128/README.md`; manifest: `SHA256SUMS.txt`.
- This closes only one direct Logcat path on API 35; T122 remains open for API 29 intermittent timeout explanation, live HID, remaining configured emitters/destinations/failure paths, production signing/runtime and independent candidate review.
- T121 candidate-e703 independent review remains pending; its packet includes a 12-row historic-gap execution map (9 rows map to 7 passing suites; 3 no report). T123 target-refresh owner packet remains pending. Preserve the e703 candidate worktree until these reviews/evidence are settled.
## Resume verification — 2026-11-27

- Resumed the active Feature 065 work. The evidence manifest for `evidence/candidate-e703-t121-inventory-refresh-20261128/` currently has 19 entries and all 19 hashes match.
- Re-ran `verify-t121-e703-review-worklist.ps1` against clean candidate `D:\temp\chimali-sec065-candidate-70` at commit `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`: PASS (13 modules, 732 files, 638 usages/worklist rows, 498 blank-boundary rows; 16 changed-source reviews, 621 carry-forward confirmations, and one new usage remain pending; VaultState XML 2/2).
- Re-ran `verify-t121-e703-historical-gap-map.ps1`: PASS (347 exact unresolved IDs/source hashes; 25 rows mapped to 24 suites / 75 passing tests; mapping is execution evidence only and closes no semantic outcome gap).
- `adb devices -l` currently shows only API 35 emulator `emulator-5554`; no physical API 29 handset is connected. The e703 T122 direct-Logcat diagnostic probes remain complete as documented, but reviewer carry-forward is pending.
- Historical handoff note (superseded 2026-11-28): T121 and T122 e703 review packets were pending at that checkpoint. T121 is now complete with accepted limitations; the independent T122 e703 carry-forward/direct-Logcat review is complete with limitations; the T123 target packet is independently accepted with limitations, while authenticated owner/admin acceptance and publication remain pending.
- `tasks.md` still has exactly T121, T122, and T123 unchecked. Do not mark them complete without their remaining review/runtime/owner gates. Preserve all staged and unstaged state in the main checkout. Keep `D:\temp\chimali-sec065-candidate-70` while the candidate-bound work remains open; do not clean it yet.

## T121 full-capture evidence-ID mapping — 2026-11-27

- Inspected the retained exact e703 capture bundle `D:\temp\sec065-t123-candidate-main-v3-20261128\360623b6-ee54-4bfc-9f16-30d54583fb6e` (bundle SHA-256 `29d4e6dc3edfa23725df2937ff7c16b7230ed7cf35f6359f5af6ee8598176a40`). It contains 266 JUnit XML files / 297 unique suites / 1,902 tests, with zero failures, errors or skips.
- Added a reproducible name cross-reference between each of the 347 still-open historical-gap usages' recorded `evidence_ids` and exact simple-name suite tokens in that complete capture. It records 102 usage/suite links: 85 unique unresolved usages, 65 suites and 687 unique passing test cases. The map verifies exact e703 source paths/hashes, recorded evidence references, report SHA-256 values, and run/candidate identity.
- This is execution evidence only. It does not confirm assertion adequacy or close any historical owner/outcome gap; all 347 remain open. The earlier narrower source-class method remains 25 usages / 24 suites / 75 tests. The two counts use different linkage rules and are separately documented.
- New record: `evidence/candidate-e703-t121-inventory-refresh-20261128/t121-e703-evidence-id-capture-report-map.md`; CSVs, generation identity, and verifier are in the same sidecar. The full suite reports remain in the existing external run bundle (not copied).
- The sidecar contains 30 hash-pinned files; all manifest entries currently verify. Candidate e703 remains clean. No tests were rerun, candidate files changed, or baseline/reviewer states modified. T121/T122/T123 remain unchecked pending substantive review/evidence/owner gates.

## T122 full-capture source-matrix cross-reference — 2026-11-27

- Reconciled all 56 production-source paths in the reviewed T122 matrix to the existing e4-to-e703 Git-blob comparison; all remain equivalent. The matrix has 72 usage-ID references; 71 remain active in e703 and one Bluetooth HID owner row is retired with the removed implementation.
- The already pinned e703 full-capture evidence-ID map links 39 active T122 usage IDs across 34 of 56 matrix source rows to 37 passing suites / 485 unique cases (47 usage/suite links); 22 matrix rows have no exact suite-name match in the full e703 report index (rows 2, 3, 4, 6, 8–12, 14, 18–20, 23, 27, 42–44, 48–49, 55 and 56; row 56 is the removed HID implementation); those rows nevertheless cite 89 existing evidence files and all 89 are present.
- Added `evidence/verify-t122-e703-capture-report-crosswalk.ps1`, its generated report-link CSV, 22-row unmatched-report worklist, and verification output. It validates matrix/source path parity, clean candidate identity, all 56 source states/hashes, full-run report digests and counts. The T122 source-equivalence packet and evidence index were updated with this limited result.
- These test names and pass counts do not establish that the suites cover the T122 emitters, destinations, sensitive transformations or failure behavior. T122 remains open for independent disposition, production-signing/runtime, live HID, API 29 behavior, and remaining destination/emitter coverage. No new product tests were run.

## T122 changed-test-source capture audit — 2026-11-27

- Compared four T122-related diagnostic test-source paths between clean reviewed e4 and clean candidate e703. The configured-writer Android test and FIDO notification device test changed; both have exact e703 full-capture reports with 2/2 passing tests. The direct `BaselineMeasurements` Logcat debug source is unchanged; its diagnosticRelease variant changed. Both diagnostic variants have separate exact-e703 API35 1/1 passing probe outputs.
- Added `evidence/t122-e703-changed-test-source-capture-audit.md` and a reproducible source/blob/report verifier plus CSV. Full report SHA-256 values, test-source Git blob IDs, and e703 source hashes are pinned. The e703 packet and evidence index now reference the audit.
- These runs do not by themselves establish all T122 emitter/destination/failure outcomes, production signing, physical/API29 behavior, or independent carry-forward. T122 remains open; no tests were rerun during this audit.

## T121 changed/new usage capture cross-reference — 2026-11-27

- Mapped all 17 rows from the e703 T121 review delta to exact e4/e703 source hashes and current report identities. Fourteen usage rows map to 14 suites / 101 passing cases; one direct Logcat diagnosticRelease 1/1 probe is explicitly separate; three rows have no exact report-name match (`U-APP-MNEMONIC-LEAK-TEST-001`, `U-CLIP-OBSERVER-ISOLATION-TEST-001`, and `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001`).
- Added `t121-e703-changed-usage-capture-map.md`, its CSV, generation/verification output and script to the candidate-e703 sidecar. The script verifies clean e4/e703 identities, prior/current source hashes and exact run/probe report digests. No tests were run to create this map; it consumes retained reports.
- The 16 changed existing dispositions still require independent reassessment; the new VaultState usage still needs review. The three missing report names do not prove lack of indirect exercise. T121 remains unchecked.
## T121 changed/new usage capture cross-reference — 2026-11-27

- Mapped all 17 rows from the e703 T121 review delta to exact e4/e703 source hashes and retained report identities. Fourteen usage rows map to 14 suites / 101 passing cases; a direct Logcat diagnosticRelease 1/1 probe is explicitly separate; three rows have no exact report-name match (`U-APP-MNEMONIC-LEAK-TEST-001`, `U-CLIP-OBSERVER-ISOLATION-TEST-001`, `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001`).
- Added the map, CSV, verification output, and generator to the e703 sidecar. The verifier confirms clean e4/e703 checkouts, source hashes, candidate identity, report digests and counts. All 30 sidecar manifest entries match.
- Updated the latest T121 evidence-index row with the refreshed packet and sidecar digests. `git diff --check` passes for `evidence/index.md`, `handoff.md`, and `tasks.md`; the candidate worktree remains clean.
- Execution mapping does not close semantic review. The 16 changed existing dispositions need independent reassessment, the new VaultState usage needs review, and all 347 historical owner/outcome gaps remain open. T121 remains unchecked. T122 and T123 also remain unchecked; see their candidate-review and owner/runtime gates above.
## T122 API 29 deletion retry source-identity supplement — 2026-11-27

- Confirmed T122 matrix row 54 `CredentialManagementViewModel.kt` is source-identical between e4 and e703 (Git blob `f2e3ad033770caec21026ba9670393d60b893c35`; e703 SHA-256 `819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d`), matching the API 29 follow-up's candidate-6ca source hash.
- Updated the candidate-e703 T122 reviewer packet and evidence-index row with the prior physical Mi A2/API 29 synthetic retry: one intermittent state timeout in the original five direct repeats; the enhanced diagnostic variant then passed 11/11 without reproducing the failure. The initial failure remains unexplained.
- The retry was on candidate 6ca with an isolated diagnostic build, temporary R8 keep rules and a development signing key. It is source-identity support, not an e703 run or production-R8/signing evidence. ADB currently exposes only the API 35 emulator, so fresh physical API 29 diagnosis is unavailable.
- Candidate-e703 T122 independent disposition remains pending. T122 is unchecked; do not treat source identity or the later passes as closing row 54 or the original failure.

## T122 source-name test cross-reference — 2026-11-27

- Inspected the 22 T122 matrix rows without exact evidence-ID suite-name matches. Added `evidence/verify-t122-e703-source-name-test-crosswalk.ps1` and generated a supplemental map for same-module test sources through exact same-package filename/token matches or fully-qualified type imports, with exact JUnit suite names/nested prefixes.
- The crosswalk links 16 rows to 44 unique passing candidate-e703 suites / 392 unique tests. It verifies e703 source and test hashes, the 56-row source-equivalence register, and each report hash in retained capture `360623b6-ee54-4bfc-9f16-30d54583fb6e`.
- This is execution traceability only; the suites' assertions still need row-level assessment, and the remaining 11 rows have no match under this naming rule. It closes no emitter, destination, failure-path or terminal-outcome gap. No product tests were run.
- Updated the candidate-e703 T122 reviewer packet and evidence index. The packet now includes the API 29 deletion retry/source-identity supplement from the preceding checkpoint. Candidate e703 remains clean; T122 remains unchecked pending reviewer disposition and remaining runtime/coverage evidence.
## T121 independent review completed — 2026-11-28

- The candidate-e703 reviewer disposition is recorded in `evidence/candidate-e703-t121-inventory-refresh-20261128/t121-independent-review-refresh-packet-candidate-e70363d9-20261128.md`: Independent Security Reviewer (Antigravity session 65bf4670), 2026-11-28, **Accept with limitation for all 638 usage rows**.
- The 638-row worklist has complete reviewer dispositions and rationale fields: 621 unchanged-row carry-forwards confirmed, 16 changed existing rows reassessed, and one new VaultState usage accepted with limitations. The packet also records `RoutineCoverageExcluded.kt` as “No relevant usage / Accept.”
- Verified clean e703 candidate identity (`e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`), all 732 source hashes, all 638 worklist source/usage links, all required review fields, and exact 498-row blank-boundary subset membership and review-field parity. All sidecar manifest hashes match.
- The reviewer explicitly leaves 347 historical owner/outcome gaps and provider/native, ART/JVM heap, production-signed release, SystemUI/lock-screen/OEM, and excluded-test run limits open. T121 asks these gaps to be identified and left open where unresolved; its reconciliation and review disposition are complete with those limitations.
- Updated both T121 evidence-index entries to current packet/worklist/subset/manifest hashes and recorded `Accept with limitation`; marked T121 complete with accepted limitations. T122 and T123 remain open.

## T122 candidate-e703 review and local follow-through — 2026-11-28

- The independent reviewer completed candidate-e703 review in `evidence/t122-source-equivalence-and-candidate70-logcat-review-candidate-e70363d9-20261128.md`: all 56 source-row dispositions carry forward (2 Accept, 54 Accept with limitation); the exact-e703 API 35 direct-Logcat probes are accepted with limitations. This is a completed review disposition, not T122 completion.
- Corrected stale “review pending” language in that packet and the changed-test capture audit. The API 29 retry remains unresolved: one of five single-delete attempts timed out without diagnostic state; a subsequent diagnostic variant passed 11/11 without reproducing it. Current ADB has only API 35 emulator `emulator-5554`, so physical API 29 diagnosis cannot be done now.
- The retained T123 exact-e703 run report (`evidence/t123-coverage-candidate-e70363d9-run-360623b6-20261128.md`) records a compatible target comparison, 1,902/1,902 passing tests, configured floors passed, and eligible target ratios non-decreasing. This supports closing the candidate-bound coverage-comparison evidence item by cross-reference; it does not close T123 publication/owner gates.
- Rebuilt and reran the exact-candidate e703 direct-Logcat probes on the available API 35 emulator while the user was away: diagnosticDebug 1/1 and non-debuggable diagnosticRelease 1/1. APK/source hashes matched prior evidence, all four isolated package IDs were removed and verified absent, and no normal Chimali package was touched. Record: `evidence/candidate-e703-t122-direct-logcat-api35-offdesk-repeat-20261128/README.md`.
- The physical Mi A2 reconnected as Android 10/API 29. On a temporary build worktree at exact e703, the synthetic deletion probe's smoke run and 11/11 repeated sequences passed; the intermittent timeout did not recur. Source identity matched the e703 inventory. Isolated packages were removed and verified absent; normal app packages were untouched. Initial R8 seam failures occurred before test execution and are archived separately, excluded from the deletion count. The successful build used a broad temporary keep seam and dev signing, so production R8/signing remain unverified; preserve the prior one-in-five failure as unexplained. Evidence: `evidence/candidate-e703-t122-api29-delete-rerun-20261128/README.md`. T122 remains open; this supplemental run awaits independent reviewer disposition.

## T123 target-refresh review completed — 2026-11-28

- The target packet now records an independent reviewer disposition of **Accept with limitation** for the same-tree target refresh. I independently confirmed the packet's manifest, counters, inventory and refresh-decision hashes, plus the sealed bundle digest and exact main commit/tree/harness binding.
- This reviewer is not the repository owner/admin and has no publication authority. The trusted `review-target-baseline-refresh.ps1` workflow requires an authenticated repository owner with admin permission to accept; the guarded `publish.ps1 -RefreshAcceptedTarget` step then publishes the accepted index. Neither step has run, and `current.json` remains unchanged.
- After any owner/admin refresh and publication, run the trusted canonical candidate verifier against the newly accepted index. Keep T123 unchecked until that passes and applicable gates are dispositioned. Hosted integration remains Unverified by waiver.
- T122 remains unchecked for the unexplained API 29 timeout, live Bluetooth/HID interaction, production-signed release and physical/OEM destinations, assertion-level reconciliation of emitters/failure branches and current/rotated/fallback outputs, and the waived hosted run. The API 29 repeat passed 11/11 without reproducing the original failure. The exact candidate worktree remains `D:\temp\chimali-sec065-candidate-70`; preserve it until remaining candidate-bound evidence is resolved. Main checkout has extensive staged changes; do not commit, reset, clean, or alter staging without an explicit request.

## T122 API 29 cold first-run repeat — 2026-11-28

- Physical Mi A2/API 29, exact e703 production source hash unchanged: five fresh APK-install cycles passed on the first instrumentation invocation; the earlier first-run 10-second state timeout was not reproduced.
- A sixth APK installation stalled before instrumentation for over five minutes; the device remained responsive and no probe package was installed. It is explicitly excluded as setup-only.
- New evidence: `evidence/candidate-e703-t122-api29-cold-first-run-20261128/README.md`; its ten-entry manifest verifies. The focused reviewer packet now requests review of this series and the prior 11/11 post-smoke series.
- Temporary worktree removed; both isolated probe package IDs absent. T122 remains open pending independent disposition and the stated runtime limitations.
## T122 overall disposition packet — 2026-11-28

- The focused API 29 reviewer packet now requests two decisions: adequacy of the 11/11 post-smoke and 5/5 first-after-install evidence, and whether T122 may close with the enumerated residuals retained as Unverified.
- It lists live HID, production signing/R8, OEM destinations, five active rows without a suite-name crosswalk, hosted waiver, and T123 canonical baseline publication separately. It explicitly prevents treating T122 closure as overall release acceptance.
- Reviewer packet SHA-256 is recorded in `evidence/index.md`; T122 remains unchecked until independent disposition.
## T122 independent disposition recorded — 2026-11-29

- The reviewer updated `evidence/t122-api29-deletion-repeat-review-candidate-e70363d9-20261128.md`; verified SHA-256 `3c7011f643a64e133e0ee810ed01f35b18ba8f2141e1551f47db696969f07a0a`.
- Row 54 API 29 evidence: Accept with limitation. Overall T122: Complete with limitations.
- The reviewer leaves six residuals explicitly Unverified/Unresolved and states this is not overall release acceptance. T122 is checked complete; T123 remains open pending owner/admin accepted-baseline refresh, guarded publication, and canonical verification.
## Final T123 completion — 2026-11-29

T123 is complete with limitations. The independently accepted exact-main target refresh for run `0f359071-fb0d-40b3-bb14-f1e77f9076dc` was owner/admin accepted through the trusted workflow and published to `swe/coverage-evidence` with verified read-back (archive commit `f1a7c3d3b803c4ae955cc8b9fd64d9ac53919d0d`). Candidate run `360623b6-ee54-4bfc-9f16-30d54583fb6e` was separately published with verified read-back (archive commit `763f3106d4244199dcf6aa6fd0368b7b888e811b`). The final canonical candidate verifier reported collection/tests/floors Passed, compatibility Compatible, regression Passed, `overall_passed=true`, and no unmet reasons. Hosted integration remains waived and Unverified; this is not overall release acceptance.

Detailed final commands, workload, publication receipts, artifact hashes and the reconstructed candidate capture invocation are in `evidence/regression.md` and `evidence/t123-completion-20261129/t123-completion-record.md`. The sealed capture manifest did not retain its invocation (`invocation: null`); the command is explicitly documented as reconstructed from the immutable run identity, clean source checkout, target, harness, device and output path. Both clean temporary T123 source worktrees were removed after use; their Git branches and published evidence remain intact.

## T168 implementation continuation — 2026-11-30

- Current implementation worktree: `D:\temp\chimali-sec065-remediation-ebbfcd`, branch `codex/sec065-t168-remediation`, HEAD `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47`. The owner already created this base commit on 2026-11-30 at 14:33 (`feat(security): retain coverage and secret cleanup review evidence`); it binds the earlier evidence delivery and is the parent of this remediation worktree. T168 implementation edits described below were made after the branch was created at 14:52 and remain uncommitted. Preserve this worktree and do not confuse the existing base commit with a freeze of the current remediation diff.
- Suggested manual freeze commit subject: `fix(security): remediate T168 findings and add regression coverage`. After the owner reviews and creates the commit, record its exact commit and tree identities before candidate capture; the existing `00dfb94` candidate remains historical.
- Added and exercised a separate `:macrobenchmark` test module targeting a release-derived, minified, non-debuggable, profileable `.benchmark` app package. Reproduction command: set `ANDROID_SERIAL=2ac6876`, then run `gradlew.bat :macrobenchmark:connectedBenchmarkAndroidTest -P 'android.testInstrumentationRunnerArguments.class=com.chimali.macrobenchmark.CredentialListScrollBenchmark' --no-configuration-cache`. The physical API 29 Mi A2 run passed `scrollCredentialList`: 1 test, 5 measured iterations, 5 Perfetto traces. The local JSON reports median frame count 171, frame-duration CPU P50 9.33 ms / P90 21.61 ms / P95 29.98 ms / P99 245.69 ms. JSON and traces are under `macrobenchmark/build/outputs/connected_android_test_additional_output/benchmark/connected/Mi A2 - 10/`; they are local, uncommitted diagnostics, not candidate-bound evidence or a comparison against a prior baseline. API 29 used `CompilationMode.Ignore()`; these measurements are device-specific and are not a release performance claim.
- The test selects Vault on first-run onboarding only when needed, denies nonessential location / Play Protect upload prompts, creates 12 synthetic password entries through the isolated app UI, confirms visible rows, cold-launches, and checks that down/up swipes change the visible row set. No real credentials or the normal `com.chimali` app package are used. The benchmark app data is removed by the connected test task after execution.
- The first minified launch exposed an AndroidX lifecycle/Arch Core ABI failure (`NoSuchMethodError` on `ArchTaskExecutor.isMainThread`, followed by an internal map method failure). Keeping `androidx.arch.core.**` in the app shrinker rules resolved startup; the subsequent connected benchmark reached and completed the workload. Keep the rule unless a narrower verified fix is established.
- Extended the cause-free Bluetooth permission handling across all `BluetoothPermissionDenied` returns from `getProfileProxy`, `registerApp`, and stale `unregisterApp`, so no platform `SecurityException` message/cause is exposed. `BluetoothHidDeviceWrapperPermissionFailureTest` now asserts cause-free errors for all three paths and passes 4/4 tests on the Android host task.
- Added method-and-argument-specific display names to every parameterized test in `BluetoothHidCallbackCoordinatorTest`, `BluetoothHidDeviceWrapperIncomingReportTest`, and `AuthenticationIntegrationTest`. The exact three-suite Android Host rerun passed 102/102 tests (43 + 32 + 27), with zero failures/errors/skips; all 102 XML test-case names are unique and include the originating method, and parameterized rows include their argument values. XML is in `feature/fido2/build/test-results/testAndroidHostTest/`. This is fresh implementation-worktree validation, not candidate-bound review evidence; historical T161/T168 XML was not changed.
- Latest full regression rerun: `gradlew.bat :feature:fido2:testAndroidHost :core:domain:testAndroidHostTest --no-configuration-cache` passed **1,484 tests across 201 XML reports**, zero failures/errors/skips (FIDO2 1,379/177; domain 105/24). This includes the added Bluetooth failure-path test and all updated parameterized suites; reports are in the worktree build directories and remain implementation-worktree evidence only.
- The full project local CI pipeline then passed with `.\tools\local-ci.ps1 -NoFix -NoConfigurationCache` (142 seconds): Ktlint, Detekt, release lint, all configured compilation checks, regular unit tests, and common/security/domain/FIDO Android Host tests all passed. The four host suites contain **1,610 tests across 224 XML reports**, with zero failures/errors/skips (common 51/9; security 75/13; domain 105/24; FIDO2 1,379/178). The run did not request `-RunCoverage`, so it did not execute connected coverage or hosted integration.
- After adding stronger dependency-injection, build-variant privacy, and navigation-argument assertions, the full pipeline was rerun and passed again: `.\tools\local-ci.ps1 -NoFix -NoConfigurationCache` completed successfully. The current four KMP Android Host report sets contain **1,612 tests across 224 XML reports**, with zero failures/errors/skips (common 52/9; security 76/13; domain 105/24; FIDO2 1,379/178). This includes a true/false debug-build classification test and an explicit `HdkManager` binding assertion. As before, no connected coverage or hosted integration was included.
- Additional physical API 29 Mi A2 instrumentation passed: `:app:connectedAndroidTest` produced 3/3 passing `VaultPasskeyWiringTest` cases (Gradle ran the entire class despite the requested method filter), including resolving the concrete `AndroidClipboardManagerService` in either production module order. The suite uses synthetic records and isolated `.shrunk` test package data with teardown cleanup. `:feature:vault:connectedDebugAndroidTest` passed 1/1 `VaultNavigationInstrumentationTest`, confirming the selected UUID is delivered to and rendered by the card-detail destination. XML reports: `app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-Mi A2 - 10.xml` and `feature/vault/build/outputs/androidTest-results/connected/debug/TEST-Mi A2 - 10.xml`. These device runs are implementation-worktree validation, not candidate-bound evidence.
- The production app wiring test was repeated after that initial run using an explicit variant selection: `$env:ANDROID_SERIAL='2ac6876'; .\gradlew.bat :app:connectedAndroidTest -PchimaliTestBuildType=shrunkDebug -P 'android.testInstrumentationRunnerArguments.class=com.chimali.di.VaultPasskeyWiringTest' --no-configuration-cache`. The resulting XML again reports **3 tests, 0 failures/errors/skips**. Keep the production app test command separate from the clipboard-only audit target.
- Prebuilt the isolated heap-audit APK pair from this uncommitted worktree on D: with `$env:ANDROID_SERIAL='2ac6876'; .\gradlew.bat :app:assembleHeapAudit :app:assembleHeapAuditAndroidTest -PchimaliTestBuildType=heapAudit --no-configuration-cache` (the instrumentation assemble task exists only when `heapAudit` is selected as `testBuildType`). APKs: `app/build/outputs/apk/heapAudit/app-heapAudit.apk`, 124,549,371 bytes, SHA-256 `4254D940364CF7C403D1122F134698CF1A6CCBEF91B98D1202BF71527D7CAF4D`; `app/build/outputs/apk/androidTest/heapAudit/app-heapAudit-androidTest.apk`, 4,090,838 bytes, SHA-256 `D0C14F7E9E6ECB1AD3DAA18ECACBA607C12CEA3F97E4E7611B6B9F367300D175`. This only verifies the local variant builds; it is not a heap capture or candidate-bound evidence. After manual commit, rebuild from the exact commit and require both hashes to match before using these results for a capture; if either changes, recapture and bind to the rebuilt pair.
- Ran the four `LeakCanaryMnemonicOwnerTest` lifecycle cases on the physical Mi A2/API 29 using the `heapAudit` test build type and no `sec065HeapRunId` (so no heap dumps were taken): `vaultPasswordAndCardDisposalClearsSyntheticPayloadOwners`, `activityDisposalClearsSyntheticMnemonicOwnerWithoutRetainingLifecycleObjects`, `credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners`, and `vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners`. XML `app/build/outputs/androidTest-results/connected/heapAudit/TEST-Mi A2 - 10.xml` reports **4 tests, 0 failures/errors/skips**. All fixtures are generated synthetic markers and each test performs teardown cleanup. The first run logged a test-APK `LeakCanaryFileProvider` crash because its classloader could not find `kotlin.jvm.internal.Intrinsics`; an explicit `androidTestImplementation(libs.kotlin.stdlib)` did not change the APK and was reverted. The initial manifest was in an unrecognized source-set directory, so it did not affect the merged test APK. Corrected this by placing the provider-removal directive at `app/src/androidTestHeapAudit/AndroidManifest.xml`; rebuilding confirmed the merged heap-audit test manifest contains no `LeakCanaryFileProvider`. A follow-up Mi A2/API 29 run passed all four lifecycle cases (4/4, zero failures/errors/skips); device logcat has no provider/ClassNotFound crash after the earlier 17:05 failures. Final APK hashes: target remains `4254D940364CF7C403D1122F134698CF1A6CCBEF91B98D1202BF71527D7CAF4D`; test APK is now `BCC8253FA5182A10488090CA8904CA28FCAF1BD2B5613E0967B0C0BB5B269736` (replaces the earlier pre-candidate test APK hash). Both hashes are from this dirty worktree and are not candidate-bound. This was not a heap capture or HPROF evidence; no `sec065HeapRunId` was provided.
- The first full CI attempt exposed formatting issues in the new benchmark module and remedial FIDO2 edits, then Detekt findings for an oversized assertion-use-case test class, an unused constant, an explicit test exception throw, and the fail-closed extension provider's intentional null result. Fixed formatting, moved the signature/exceptional-cleanup cases to `GetAssertionSignedAuthenticatorDataTest`, removed the unused constant, used `error()` in the synthetic test callback, and documented the narrow Detekt suppression on the always-null unsupported-extension method. The final full local CI run above passes without suppressing broader rules.
- `git -c core.whitespace=cr-at-eol diff --check` passes after these edits.
- The benchmark implementation is built into the same uncommitted worktree; its one successful device report is the current device validation. Earlier failures were setup/automation failures and are not counted as passing runs.
- T168 remains unchecked. The 00dfb94 independent disposition still has 343 unresolved rows; source remediation, rationale proposals, and this local device run are not candidate-bound and do not replace candidate refresh or independent reassessment. Applicable runtime/heap evidence and unresolved owner outcomes remain open.
- Exact passing JUnit XML: `macrobenchmark/build/outputs/androidTest-results/connected/benchmark/TEST-Mi A2 - 10.xml`. The result has 1 test, 0 failures/errors/skips, elapsed 198.813 seconds. Run identity is local to this worktree and has no immutable candidate commit binding.
- Next implementation workflow: the user reviews and manually commits this worktree; then capture a fresh candidate from that exact commit, refresh candidate-bound evidence and inventory digests, and give the exact candidate package to an independent reviewer for the 343 unresolved rows. Do not treat the implementation-author rationale register, local benchmark traces, or fresh parameterized XML as reviewer dispositions. At the initial checkpoint, no other source-level code change was identified from the 00dfb94 review; a later ownership audit found one additional transfer-order fix documented below; T168's remaining blockers are candidate-bound evidence and independent owner/outcome decisions.

- Follow-up source audit after the heap-audit provider fix found the same exceptional ownership-transfer ordering in `GetAssertionUseCase`: it set `outputReleased` before allocating the `Outcome.Success` wrapper. Moved wrapper construction before the transfer marker so an allocation failure remains covered by `finally` cleanup. The existing `GetAssertionSignedAuthenticatorDataTest` exercises successful assertion ownership; focused `:feature:fido2:testAndroidHost --tests com.chimali.fido2.domain.usecase.GetAssertionSignedAuthenticatorDataTest` passed (BUILD SUCCESSFUL, 56 tasks; test report under `feature/fido2/build/test-results/testAndroidHostTest/`). This source edit is uncommitted and requires inclusion in the eventual freeze commit, candidate-bound validation, and independent review.

- A second transfer-order audit found `decodeOptions` relinquished its `GetAssertionOptions` and converted client-data-hash owners before allocating `DecodedAssertionOptions`. It now retains those owners through wrapper construction and clears them only after successful construction; the `finally` path erases the RP owner, options-owned RP text, and converted hash on failure. Focused CTAP host suites passed: 20 `Ctap2GetAssertionHandlerTest` cases and 3 `Ctap2GetAssertionMalformedSelectorTest` cases, zero failures/errors. This fix is also uncommitted and needs candidate-bound validation/review.

- After both ownership-transfer fixes, the complete `tools/local-ci.ps1 -NoFix -NoConfigurationCache` pipeline passed (122.74 seconds): Ktlint, Detekt, release lint, configured compilation, unit tests and all four KMP Android Host groups. Current reports contain 1,612 tests across 224 XML reports with zero failures/errors/skips (common 52/9, security 76/13, domain 105/24, FIDO2 1,379/178). `git -c core.whitespace=cr-at-eol diff --check` passes. This run is from the dirty implementation worktree and is not candidate-bound; hosted integration and connected coverage were not run.

- The same uncommitted remediation diff is now also present in `D:/octav/source/repos/Chimali` on `lab/or/chimali` so the owner can inspect and commit it from that branch. The original `D:/temp/chimali-sec065-remediation-ebbfcd` worktree remains as the preserved source/validation copy. Both are based on `ebbfcd4c`; only one copy should be committed. No files are staged.

## T168 committed-candidate continuation — 2026-12-01

- Current checkout: `D:\octav\source\repos\Chimali`, branch `lab/or/chimali`, commit `0fef38a219f01d17fe438899b45caf523c5b033f`, tree `eef13cad10e47524ed318f00be5c1036ead71a09`; working tree was clean before this handoff update. The owner committed the remediation manually. This supersedes the prior handoff statements that implementation was uncommitted.
- Full local validation on this exact commit passed: `tools/local-ci.ps1 -NoFix -NoConfigurationCache` (Ktlint, Detekt, release lint, compilation and configured Android Host tests). This is local validation only; no candidate-bound integration/coverage capture or hosted integration acceptance was produced.
- A new 347-row independent-review packet is under `evidence/t168-candidate-0fef38a-20261130/`. `refresh-crosswalk.py` computes SHA-256 over raw Git blob bytes. Verified crosswalk result: 346 unchanged source blobs vs 00dfb94, one absent source path (the credential-list benchmark moved to the new `:macrobenchmark` module). All reviewer disposition fields are blank. `SHA256SUMS.txt` pins the packet, response CSV, crosswalk summary and generator.
- Current remote `origin/main` is `f1fd56baf8641cea99edc7fafa8725fdda21044c`. The local accepted coverage index under `D:\octav\coverage-local-validation\baselines\current.json` points to `fa93a40cf34f6e130f7e4c79a4b55886d9afe9f2` and cannot support a comparison against current main. Do not run canonical candidate comparison against it.
- T168 remains open: independent review of the 347 rows, fresh accepted baseline/candidate comparison, candidate-bound runtime/heap evidence, and reviewer independence record remain outstanding. The prior 00dfb94 packet and reviewer findings are historical and unchanged.

## T168 target refresh review handoff — 2026-12-01

- Fixed the coverage harness classifier so projects applying `com.android.test` are excluded from production ownership discovery. Ordinary unmapped production source modules remain rejected. Change is frozen at local commit `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4` on `codex/unvetted/t168-test-module-coverage`; no push. Full local CI and policy suite 580/580 passed; proof-bound candidate APK preparation passed.
- Using that harness, transformed target capture `5826020c-430c-4dc2-82cd-3bee8014a5ae` completed on API 35 emulator. Verifier decision is TargetBaselineRefresh Eligible; collection complete, tests and floors passed, publication pending, integration Unverified. Run manifest, inventory, counters and verifier digests are recorded in `evidence/t168-target-refresh-review-72d7c2a-20261201/review-packet.md`.
- Exact-run reviewer packet and SHA manifest are integrity-checked. All captured artifact hashes verify; current live main still matches `f1fd56baf8641cea99edc7fafa8725fdda21044c`; harness checkout is clean. Reviewer and authenticated owner/admin acceptance are pending. Do not publish until both gates pass. Candidate `0fef38a2` capture must use the newly published target bundle and regenerated exact-tree removal proof.

T168 candidate removal-proof preparation: draft `D:\temp\t168-removed-module-proof-0fef38a-target-5826020c-draft.json` binds candidate `0fef38a`/tree `eef13cad`, protected original main `f1fd56b`/tree `3a41f6d`, tested target `7b9636c`/tree `8830363`, exact target inventory digest and refreshed target counters digest `10a2d3fb...`. The trusted `Test-RemovedModuleProof` function returned valid against the refreshed run counters and `:core:bluetooth` allowance. This remains a draft until target run 5826020c is reviewed and published; do not capture candidate using it before archive read-back.

## T162 refreshed target publication and candidate comparison — 2026-12-01

- Owner acceptance was recorded through the trusted authenticated owner/admin workflow. After the first receipt's retry-directory path was rejected before archive mutation, the workflow was rerun to produce a receipt using the publisher's canonical retained-verification path. No trusted tooling was modified. Guarded publication of target run `5826020c-430c-4dc2-82cd-3bee8014a5ae` then succeeded to `swe/coverage-evidence`; receipt reported `content_readback_verified=true`, archive commit `f882791344e10b2d378ce2cc0abcb615b4ad94d2`. The remote ref and accepted index were re-read, and the acceptance-record digest matched the index. Protected `main` remained `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487` after comparison.
- Candidate `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09` capture `54e341fc-4cf0-4ce6-846c-3cc69b20ddb1` completed on the same API 35 x86_64 emulator and harness as the refreshed target. All 1,910 of 1,910 executed tests passed; five non-required tests were skipped. Collection and coverage floors passed. The exact V2 removal proof binds the candidate and refreshed target identities and target inventory/counters; it preserves target Bluetooth counts (304/365 instructions; 12/21 branches) and excludes that removed module from the candidate aggregate (106,555/156,418 instructions; 68.122%).
- The accepted-index resolver and verifier were replayed from retained evidence with `-ComparisonOnlyTransformedTarget`: compatibility Compatible, regression Passed and `comparison_result=Passed`. Promotion remains false, integration Unverified and `overall_passed=false`; this is not release approval. The post-capture console warned `run-as: unknown package: com.chimali.fido2.test` while attempting to remove the temporary test-filter file after Android had uninstalled the package. This did not create a collection error; file removal could not be independently observed and remains unverified.
- The refreshed target packet records approval for target refresh only. The owner subsequently identified the third-party reviewer as G.H.; the role and an explicit independence attestation were not supplied, so independence remains unverified. This is disclosed as a record limitation. T162's scoped target publication and comparison evidence is recorded in `evidence/t162-canonical-comparison-5826020c-54e341fc-20261201.md`. The 90.9 MB retention package at `evidence/t162-retained-candidate-54e341fc-20261201/` preserves exact candidate/target bundles, acceptance/review/publication records, trusted harness inputs and a successful comparison replay; after recording G.H., the nested reviewer digest manifests and 7,054-file retention manifest were regenerated and verified with zero mismatches.
- T162 scoped comparison is complete with limitations. T168 remains unchecked: its 347 owner-outcome dispositions and other runtime/heap/release gates are not closed by this coverage comparison.
- Cleanup note: the candidate checkout at `D:\temp\chimali-t168-candidate-0fef38a` was clean and its commit is preserved on `lab/or/chimali` and in the retained package. `git worktree remove` unregistered it but failed to delete its generated files (`Invalid argument`); the remaining directory is about 1.14 GB and has no `.git` metadata. A follow-up recursive removal was blocked by automatic safety review. Do not mistake it for an active registered worktree; remove that exact temporary directory manually if space is needed.


## T168 continuation update - 2026-12-01

### Current checkout and change boundary

- Checkout: D:/octav/source/repos/Chimali, branch lab/or/chimali, HEAD 0fef38a219f01d17fe438899b45caf523c5b033f / tree eef13cad10e47524ed318f00be5c1036ead71a09.
- The worktree is modified. T168 source/test changes are unstaged; a large T162 retention/comparison evidence set remains staged. Preserve this mixed state and avoid blanket staging or committing. The owner has asked to commit manually; Codex did not commit.
- The original independent T168 review is bound to 0fef38a: 347 rows, 4 accepted with limitations, 343 unresolved, overall Do not approve. Preserve its CSV and disposition unchanged.

### Candidate-bound reviewer follow-up

- Reviewer packet: evidence/t168-candidate-0fef38a-20261130/t168-review-follow-up-packet-0fef38a-20261130.md.
- Packet manifest: evidence/t168-candidate-0fef38a-20261130/t168-review-follow-up-packet-SHA256SUMS.txt; all 23 listed packet/addendum artifacts were rehashed and matched on 2026-12-01.
- The packet covers candidate-bound clipboard, heap, instrumentation, test-report attribution, inventory-rationale, benchmark-path and Vault returned-state addenda. It requests a separate row-specific supplemental reviewer disposition. The original review remains unchanged and T168 is open.
- A reviewer can assess this packet now because its captures bind to 0fef38a. Worktree-only remediations below are not part of that candidate and cannot be accepted as candidate fixes until the owner commits them and a refreshed candidate is created.

### Latest modified-worktree implementation and validation

- Clipboard observer harness now provisions its random synthetic expected token through an explicit instrumentation intent extra; targeted .shrunk instrumentation passed 1/1 on API 35 ATD and 1/1 on physical Mi A2/API 29. Evidence: evidence/t168-clipboard-observer-isolation-worktree-20261201.md.
- Shared preferences serializer clears its temporary protobuf byte buffers and removes parse/I/O causes from the fixed corruption error; common tests and KtLint passed. A synthetic LocalProfileLifecycleTest device run passed 7/7 on Mi A2/API 29. Evidence: evidence/t168-user-preferences-serializer-buffer-cleanup-worktree-20261201.md and evidence/t168-wallet-seed-persistence-device-worktree-20261201/.
- Passkey UTF-8 sizing no longer instantiates CharsetEncoder; malformed surrogate rejection remains. The synthetic API 35 heap capture found 0/5 expected markers rooted at terminal (positive control remained rooted); unrooted matches remain and no zeroization/physical-erasure claim is made. Evidence: evidence/t168-passkey-heap-worktree-api35-20261201.md; restricted HPROFs are outside Git at D:/SEC065-heap-t168-worktree-api35-20261201.
- Vault delete now clears the successful aggregate tombstone state in a finally path, including SQL deletion failures. Vault module suite passed 101 tests across 23 reports and KtLint passed; assertions check zeroed arrays and sanitized error results.
- Macrobenchmark no longer interpolates all visible TextView text into assertion failures. Its teardown clears app data only when the target is exactly com.chimali.benchmark. The benchmark compiled and passed KtLint; physical Mi A2/API 29 connected benchmark passed 1/1 with five measured iterations and asserted pm clear success. Evidence: evidence/t168-benchmark-fixture-cleanup-worktree-api29-20261201.md (manifest alongside it).
- Full tools/local-ci.ps1 -NoFix -NoConfigurationCache passed on the modified worktree in 227.8 seconds: KtLint, Detekt, release lint, compile-all, unit tests and KMP Android Host tests. The benchmark device test above was separate. This does not establish hosted integration or candidate-bound acceptance.
- Evidence-index validation after adding the benchmark note passed: 1,083 records, 0 errors, 3,931 artifact hashes and 20/20 synthetic invalid records rejected. The report is at ignored build output build/t168-evidence-validation-post-benchmark-20261201.md.

### Next required sequence

1. The owner manually commits the desired T168 worktree changes while preserving the already staged T162 evidence boundary.
2. From that exact commit, refresh candidate-bound inventory, coverage/runtime/heap evidence and the independent-review packet; do not transfer old candidate dispositions automatically.
3. Obtain candidate-specific independent supplemental review. Keep rows unresolved where the new candidate still lacks required evidence and keep T168 unchecked until all specified gates are satisfied.

The latest benchmark source, serializer, Vault, observer, and passkey changes are modified-worktree work only. No push or commit was performed. Current T168 status: open.

## T168 continuation — reference-aware heap correction (2026-12-01)

- Current checkout is `D:\octav\source\repos\Chimali`, branch `lab/or/chimali`, HEAD `cc47ffebca82b082fb5a71511a72de6e22ce0c52`. Candidate `15473c612ff89c472805f945170854afad6d0bc3` is an ancestor; its candidate-bound review remains **Do not approve** with 343 of 347 rows unresolved. The worktree is dirty and the owner commits manually. Do not overwrite the original response or disposition.
- Found an analyzer defect in `tools/security/HeapMarkerInspector.java`: the previous traversal followed `java.lang.ref.Reference.referent` as a strong edge. This produced false Cleaner/Keystore rooted paths. The current working-tree analyzer skips that weak-reference edge; source SHA-256 is `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`.
- Reanalyzed all 32 candidate-15473c6 HPROFs (16 physical API 29, 16 API 35). All analyses succeeded, all positive controls remained rooted, and the corrected cohorts match: mnemonic 0/4 rooted at disposed/terminal; passkey 0/5 terminal; Vault note 0/7 disposed/terminal; Vault password/card 0/21 disposed/terminal. API 29 raw manifest: 97 entries, SHA-256 `e8298f14604bbf6bd5d3b841f896d4032a050d4d24d784b127198cf0c50e9bc9`; API 35: 95 entries, SHA-256 `331d7c5a41dcace2151a8d72df99bce7e5d282e34136c83d66553945315cefd7`.
- The same defect affected the earlier candidate `0fef38a`; reanalyzed its 16 API 29 and 16 API 35 HPROFs. The preliminary API 29 mnemonic provider-retention and API 35 passkey Cleaner/ICU rooted-path interpretations are withdrawn. Corrected API 29 mnemonic disposal/terminal is 0/4; corrected API 35 passkey terminal is 0/5. Old-candidate supplements bind 52 files each, with zero digest mismatches; both raw folders have protected root ACLs and no unexpected allow ACEs.
- Current candidate correction report: `evidence/t168-candidate-15473c6-20261201/t168-reference-aware-heap-analysis-correction-20261201.md`. Candidate reviewer follow-up: `evidence/t168-candidate-15473c6-20261201/t168-independent-review-follow-up-candidate-15473c6-20261201.md`; its 25-entry manifest verifies (SHA-256 `19297fd717b99dc9ad5acca9253171bcb2f18db998f353250d1178e4c9889318`). Old-candidate corrections and refreshed review packet are under `evidence/t168-candidate-0fef38a-20261130/`; the 25-entry packet manifest verifies (SHA-256 `423dca65dee06f91ac710107d73dade51e53129266d79cdb93075b502060fef2`).
- The independent reviewer must reassess the corrected heap evidence and affected rows. Unrooted marker matches remain of unknown origin/lifetime; no zeroization, provider/native/database, or physical-erasure claim is made. T168 remains unchecked and the original 343 unresolved outcomes remain open.
- The temporary analyzer class directory `D:\temp\sec065-inspector-refaware-20261201` contains four compiled `.class` files and has no external process reference. Automatic action review blocked both recursive and individually scoped deletion attempts; the directory remains. The previously queried candidate `classes.jar` was not locked at the last check.

## T168 continuation checkpoint — 2026-12-01

- Revalidated the candidate-specific inventory with `verify-candidate-source-inventory.py`: candidate `15473c612ff89c472805f945170854afad6d0bc3` / tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`, 731 files, 637 usage rows, zero errors.
- Revalidated `t168-independent-review-follow-up-SHA256SUMS.txt`: all 25 listed files exist and match their SHA-256 digests. The follow-up response table remains Pending. The existing completed 347-row review is still **Do not approve** with 4 accepted with limitations and 343 unresolved; do not treat it as the new follow-up response.
- Reran `tools/security/test-clipboard-controller-synthetic.ps1`: all 20 scenarios passed, including force-stop and ordinary process termination with no terminal cleanup receipt, which correctly remain Unverified.
- `git diff --check` reports CRLF as trailing whitespace in changed files; the repository's intended check is `git -c core.whitespace=cr-at-eol diff --check`. Run that form before commit.
- The owner reported Windows cannot delete a 261 KB `classes.jar` because OpenJDK has it open. This continuation found active Kotlin compiler daemon PID 74252 and Gradle daemon PID 95804, but did not identify which exact jar is locked. No Gradle build was started during this continuation. Close active IDE sync/build work and stop the daemons before retrying cache cleanup; do not force-delete a locked file.
- G.H. recorded a candidate-specific follow-up response at `evidence/t168-candidate-15473c6-20261201/t168-independent-review-follow-up-response-15473c6-20261201.md`, SHA-256 `3f3e7036a0bf001a2be8945e2baf8ed61775c48db9bc67b0dc553c535d4bf2ef`; its one-entry response manifest verifies. The 13-row follow-up records 8 narrow acceptances and 5 unresolved outcomes. It does not change the original 347-row response (4 accepted with limitations, 343 unresolved) or overall **Do not approve** disposition.
- The reviewer accepts, with limitations, the mnemonic Java-heap reachability evidence, observer isolation, benchmark execution, inventory correction, test-report correction (but the changed display-name source remains worktree-only), and LocalProfileLifecycleTest. Passkey, target-app clipboard cleanup after termination, Vault repository deletion erasure, wallet seed provider, and preferences serializer outcomes remain unresolved. Production signing/R8 and complete heap/native/provider/database/media erasure remain open. T168 stays unchecked.
- The owner's current candidate-bound changes remain uncommitted; owner commits manually. Do not change the original reviewer CSV or mark T168 complete while the unresolved outcomes and candidate-refresh gates remain open.

## T168 clipboard DI production-graph correction — 2026-12-01

- The G.H. follow-up response did not reassess `U-APP-CLIPBOARD-DI-001`. The original matrix says the candidate test does not resolve the clipboard service; this is factually incorrect. Candidate `15473c6` already resolves `ClipboardManagerService` from each separately constructed module order and asserts the concrete Android binding. It does not inspect the actual global `ChimaliApplication` graph.
- Added `application.getKoin().get<ClipboardManagerService>()` plus an `AndroidClipboardManagerService` assertion to the existing test. The full class passed 4/4 on API 35 ATD and Mi A2/API 29. Full class ran because Gradle ignored the requested single-method filter. Build variant was debuggable `shrunkDebug`, with R8 optimization disabled; no clipboard copy/clear was performed.
- Evidence packet: `evidence/t168-candidate-15473c6-20261201/clipboard-di-production-graph-worktree-20261201/README.md`; manifest pins two XML reports. It is modified-worktree evidence; the added assertion must be committed and included in a refreshed candidate before reviewer acceptance or candidate-bound claims. Keep the original response and both existing review records unchanged. `U-APP-CLIPBOARD-DI-001` and T168 remain open.
## T168 continuation — serializer byte-array cleanup test coverage (2026-12-01)

- Current branch remains lab/or/chimali; the owner commits manually. Do not commit or mark T168 complete.
- Refactored UserPreferencesSerializer to use internal withClearedBytes for the exact serializer-owned byte array on both deserialize and serialize paths. The helper erases its array in its finally block, including exceptional exits.
- Added common tests for helper cleanup on normal return and thrown failure. :core:common:testAndroidHostTest --tests com.chimali.core.common.datastore.UserPreferencesSerializerTest --no-configuration-cache passed 8/8, zero failures/errors/skips; :core:common:ktlintCheck --no-configuration-cache passed.
- Evidence bundle: evidence/t168-candidate-15473c6-20261201/serializer-buffer-cleanup-worktree-20261201/; the report and source hash values are recorded in its README and manifest.
- This remains worktree-only. It does not demonstrate clearing internal Okio/ProtoBuf/DataStore copies, immutable UserPreferences strings, file/heap/provider/native/media remnants, or production R8 behavior. Reviewer row U-PREF-SERIALIZER-001 remains unresolved. The original 347-row review and Do not approve disposition remain unchanged; T168 is open.
### Additional API 29 serializer integration run

- Reran :feature:fido2:connectedAndroidDeviceTest filtered to LocalProfileLifecycleTest after the shared serializer refactor. The physical Xiaomi Mi A2/API 29 run passed 7/7, zero failures/errors/skips.
- The instrumentation report, source hashes and APK hash are retained in evidence/t168-candidate-15473c6-20261201/serializer-buffer-cleanup-worktree-20261201/.
- This synthetic device-test build is not candidate-bound and does not establish heap, DataStore/Okio internal-copy, database/media, provider/native, or production R8 erasure. The shared Keystore alias was not removed because pre-run device state was unknown. U-PREF-SERIALIZER-001 remains unresolved and T168 remains open.

- Follow-up API 35 cohort: the same LocalProfileLifecycleTest passed 7/7 on emulator-5554 (API 35 x86_64 ATD), 0 failures/errors/skips. The XML report is TEST-LocalProfileLifecycleTest-API35-ATD.xml in the evidence bundle. Together the API 29 and API 35 reports provide two synthetic runtime cohorts, not production R8, internal-buffer or physical-erasure proof.

## T168 continuation — Vault repository deletion API 29 heap supplement (2026-12-01)

- Added an API 29 physical Mi A2 capture of the modified-worktree synthetic VaultService delete method. Instrumentation output is OK (1 test). The app/test APK hashes, source identities, capture IDs, HPROF hashes and reference-aware analysis are recorded under evidence/t168-candidate-15473c6-20261201/vault-delete-heap-worktree-api29-20261201/.
- Counts: baseline title/payload/CRDT markers 0/3, 0/3, 0/3 rooted; active 1/6, 0/4, 1/5; deleted and terminal each 0/7, 0/4, 0/4. The positive control is rooted at every stage (baseline 2/3; other stages 2/2). Active title and CRDT roots pass through the test's explicit static VaultItem owner; payload is not rooted even at active. Unrooted matches remain of unknown origin.
- Raw HPROFs and marker dictionary remain outside Git in D:\\SEC065-heap-t168-vaultdelete-worktree-api29-20261201. Folder ACL inheritance is disabled; all 13 objects were verified owner/SYSTEM only after correcting cross-volume temp-file ACLs. Audit APKs were uninstalled and no matching heapdump files remained on-device.
- This is API 29 worktree evidence only. It does not establish SQLCipher/page-cache/provider/native/media or physical erasure or production R8. Reviewer row U-VAULT-REPOSITORY-READ-OWNER-001 remains unresolved, the original Do not approve review remains unchanged, and T168 stays open.

### Focused Vault deletion review handoff

- A focused reassessment packet is available at `evidence/t168-candidate-15473c6-20261201/t168-vault-delete-api29-review-addendum-20261201.md`.
- It corrects the previous reviewer rationale: the API 29 test resolves `VaultService` from `vaultModule`, which binds `VaultRepositoryImpl`, and uses `databaseModule` backed by `EncryptedDriverFactory` / SQLite3MultipleCiphers. At capture commit `cc47ffeb`, all three production implementation blob IDs matched candidate `15473c6`; the test source and capture were modified-worktree-only. A later cancellation-propagation fix changed `VaultRepositoryImpl`; it is recorded separately and was not in the heap run.
- The packet requests a narrow disposition for `U-VAULT-REPOSITORY-READ-OWNER-001`, lists remaining database/page/WAL/native/provider/media/R8/candidate-binding limitations, and preserves the original candidate-wide `Do not approve` outcome unless an independent reviewer explicitly records otherwise.
- Do not treat the reviewer activity log pasted on 2026-12-01 as a disposition. Await the reviewer record in the addendum or a separate signed response. No commit was created; the owner commits manually.

### Vault repository cancellation propagation fix

- A focused regression test first reproduced a defect: JVM `CancellationException` was caught as `IllegalStateException` in `VaultRepositoryImpl.deleteItem` and turned into `StorageError`. Added explicit cancellation rethrows before storage handling in both `saveItem` and `deleteItem`.
- Tests cover save cancellation after command construction and delete cancellation after aggregate state is returned; both assert cancellation propagation and zeroed sensitive arrays.
- `:feature:vault:testDebugUnitTest --tests com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest --no-configuration-cache --console=plain` passes 6/6; `:feature:vault:ktlintCheck --no-configuration-cache --console=plain` passes. Retained XML and hashes: `evidence/t168-candidate-15473c6-20261201/vault-cancellation-cleanup-worktree-20261201/`.
- This fix is uncommitted and not candidate-bound. It does not establish Android runtime, SQLCipher/page/WAL, provider/native, or production R8/signing erasure. Include it in the owner's next freeze, then refresh the candidate and affected review/evidence. T168 remains open.

### Full local CI after current T168 worktree changes

- `tools/local-ci.ps1 -NoFix -NoConfigurationCache` passed in 147.05 seconds on 2026-12-01. It completed KtLint, Detekt, release lint, compile-all (including Android test source compilation), unit tests and the configured KMP Android Host Test groups.
- The first attempt stopped at Detekt `LargeClass` for the expanded `LeakCanaryMnemonicOwnerTest`. Added a documented class-level suppression because the isolated heap-audit scenarios share synthetic marker roots. The full rerun passed.
- Run record: `evidence/t168-candidate-15473c6-20261201/local-ci-worktree-20261201.md`; source hashes: `local-ci-worktree-20261201-SHA256SUMS.txt`.
- This validates the modified worktree at HEAD `cc47ffeb` / tree `f3c59769`; it is not candidate-bound. Connected-device tests, hosted integration, production signing/R8 review, and refreshed-candidate independent review remain separate gates. Owner commits manually; no commit was created. T168 remains open.

## T168 continuation — Vault save input cleanup

- Source audit found `VaultRepositoryImpl.saveItem` passed `VaultItem.payload` directly into the aggregate command, so command cleanup zeroed the payload but left the item's title and CRDT buffers for callers. The app's current ViewModel callers already clear submitted items in `finally`, which establishes consume semantics in practice.
- Made consume semantics explicit in `VaultService.saveItem` documentation. The repository now clears title, payload and CRDT buffers in an outer `finally`, including cancellation before the IO block begins and errors before command creation.
- Added assertions for successful save, cancellation before aggregate command creation, and cancellation during aggregate execution. The full `:feature:vault:testDebugUnitTest` suite passed 104/104 across 23 reports; `:feature:vault:ktlintCheck` passed.
- Evidence: `evidence/t168-candidate-15473c6-20261201/vault-save-consumes-input-worktree-20261201/README.md` and its four-entry SHA256SUMS manifest.
- These source changes are uncommitted and not candidate-bound. They do not prove SQLCipher/WAL/page-cache or heap erasure, production R8/signing, or reviewer acceptance. Owner commits manually. T168 remains open.

## T168 continuation — Vault deletion API 29 verification (2026-12-01)

- On the physical Xiaomi Mi A2/API 29, `LeakCanaryMnemonicOwnerTest.vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` passed 1/1 using the isolated heap-audit target. No `sec065HeapRunId` was supplied, so no HPROF was captured.
- `VaultPasskeyWiringTest.productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection` passed 1/1 using `shrunkDebug` on the Mi A2/API 29 and API 35 ATD emulator. The test used a UUID-addressed synthetic password entry, verified save input buffers were zeroed, verified the encrypted projection row was deleted and the aggregate tombstone was returned, then cleared the returned state.
- Isolated app/test packages were absent after Gradle cleanup on both devices. The evidence folder `evidence/t168-candidate-15473c6-20261201/vault-delete-ownership-device-worktree-20261201/` contains the three XML reports, their SHA256 manifest, source/APK hashes and scope limits.
- These runs bind to modified worktree HEAD `cc47ffebca82b082fb5a71511a72de6e22ce0c52` / tree `f3c59769b4a0892d8715ebdda6964f403516b935`, not reviewed candidate `15473c6`. The `shrunkDebug` variant is debuggable and AGP disables optimization/obfuscation; do not call this R8/release validation. Neither test proves SQLCipher/WAL/page-cache, heap, native/provider, media, or physical erasure. The reviewer still marks Vault deletion unresolved, the original candidate response remains **Do not approve** with 343 unresolved rows, and T168 remains open.

## T168 current review position

- G.H.'s 2026-12-01 follow-up response records 8 narrow acceptances with limitations and 5 unresolved supplemental rows. It preserves the original 347-row response and **Do not approve** disposition (343 unresolved).
- The present worktree fixes and device checks are not candidate-bound. Owner commits manually; after a manual freeze, refresh affected evidence and request a candidate-specific reviewer reassessment. Do not change T168's unchecked status until all required review and runtime gates are satisfied.

## T168 Vault save-ownership heap capture — API 35 (2026-12-01)

- After `VaultRepositoryImpl.saveItem` was changed to consume and clear all submitted item buffers, reran `LeakCanaryMnemonicOwnerTest.vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` with a gated heap capture on API 35 ATD (`emulator-5554`), run ID `t168vaultsaveapi35dec1`. Instrumentation passed 1/1.
- The test now checks the input item is zeroed after save, reloads the synthetic row into a distinct test-owned `VaultItem`, captures the active checkpoint, deletes the row, explicitly clears the reloaded item and closes the local Koin graph before deleted/terminal checkpoints.
- Corrected reference-aware inspector `tools/security/HeapMarkerInspector.java` (SHA-256 `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`) found baseline 0 rooted target markers; active title 1/9, payload 1/8, CRDT 1/8 rooted through the explicit test owner; deleted/terminal 0/10, 0/7, 0/7 rooted. Positive control is 2/3 rooted in all stages. Exact marker matches remain unrooted after deletion, with unknown origin/lifetime.
- Raw HPROFs and expected-marker dictionary are outside Git at `D:\SEC065-heap-t168-worktree-api35-20261201\vault-delete-save-ownership-worktree`. The 17-entry external manifest SHA-256 is `cf1b0729f8082f890dac8f842016f08ff79f87a2fdb75af9fc2e9657fddbde4a`; all entries rehashed successfully, and recursive ACL audit found no identities beyond the current operator and SYSTEM after correcting permissions inherited from Windows temp-file staging. Isolated packages were uninstalled and run-created device heapdump paths were absent.
- Sanitized outputs and limits: `evidence/t168-candidate-15473c6-20261201/vault-delete-heap-worktree-api35-save-ownership-20261201/`. This is modified-worktree evidence at `cc47ffeb` / tree `f3c59769`, not candidate-bound. It demonstrates strong Java-heap reachability only; no zeroization or SQLCipher/WAL/page/native/provider/media/physical erasure claim is made. The Vault reviewer row and T168 remain open.

## T168 current evidence-index validator result (2026-12-01)

- Ran `tools/security/validate-feature-065-evidence.ps1 -ReportRelativePath build/t168-evidence-validation-after-vault-heap-20261201.md` after adding the worktree-only Vault deletion evidence. Result: **1,083 records, 102 errors, 4,156 artifact hashes, 20/20 synthetic invalid examples rejected**. The validator report has no finding against the new Vault deletion device/heap records, but this feature-wide validation is a failure and is not a T037 pass.
- Existing findings span simulated or unknown-provenance clipboard records, inaccessible/removed historical artifact paths, stale digests in older candidate evidence, and the 00dfb94 response-template digest. That template currently has three conflicting pins: index `f53a07d7...`, its local `SHA256SUMS.txt` `4ac59889...`, and current CSV `b90bd20a...`. Do not rewrite reviewer-owned or historical artifacts to make the validator green. Resolve the provenance and digest conflict explicitly, then address remaining validator errors by row.
- Full local report: `build/t168-evidence-validation-after-vault-heap-20261201.md` (ignored build output). This is a remediation diagnostic only. T168 remains unchecked and the candidate-wide Do not approve disposition remains unchanged.

## T168 Vault SQL failure cleanup regressions (2026-12-01)

- Added regressions for a JDBC SQL read failure, an Android SQL lookup failure before save command creation, a JDBC SQL save-projection write failure after aggregate execution, and a JDBC SQL delete-projection failure. Both save failures verify submitted input buffers are cleared; the post-aggregate failure also verifies aggregate-state and command buffers. The delete failure verifies the returned tombstone is cleared.
- The write/delete failures exposed that `java.sql.SQLException` escaped Android-only error mapping. Save and delete now map both JDBC and Android SQL exceptions to the stable database error.
- All three focused tests passed; the full `:feature:vault:testDebugUnitTest` suite passed 108 tests across 23 reports with 0 failures, 0 errors and 0 skips. `:feature:vault:ktlintCheck` passed.
- Evidence: `evidence/t168-candidate-15473c6-20261201/vault-storage-failure-cleanup-worktree-20261201/README.md` and `SHA256SUMS.txt`.
- Modified worktree only, based on HEAD `cc47ffeb` / tree `f3c59769`; not candidate-bound or independently reviewed. Does not establish SQLCipher/WAL/page-cache, heap/native/provider, media or physical erasure. Reviewer outcome and T168 status are unchanged.

## T168 Vault diagnostic R8 run (2026-12-01)

- Updated `VaultPasskeyWiringTest.productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection` to inspect the synthetic record through public `VaultService.getItems(null)` calls rather than the generated SQLDelight accessor. The test clears every returned `VaultItem`.
- The first R8 attempts failed before delete assertions because R8 removed the generated accessor, then the public service method and `Outcome.Success.data` getter needed by the external test APK. Added `app/proguard-rules-diagnostic-vault.pro`, applied only to `diagnosticRelease`, to retain that service/test boundary.
- Final `diagnosticRelease` connected run passed 1/1 on the physical Mi A2/API 29. It verifies synthetic record creation, service deletion, absence afterward, submitted input buffer zeroing, and the aggregate tombstone cleanup.
- This variant remains non-production: development/debug signing and diagnostic-only R8 keep rules. It cannot close ordinary production R8/signing or the Vault erasure concern. The run is modified-worktree evidence, not bound to candidate `15473c6`.
- Report and digests: `evidence/t168-candidate-15473c6-20261201/vault-r8-diagnostic-worktree-20261201/README.md` and `SHA256SUMS.txt`.
- Gradle removed the isolated `com.chimali.diagnosticrelease` package after the run. The pre-existing `com.chimali.diagnosticrelease.t122probe` package was left untouched.
- Keep T168 unchecked. The original candidate disposition remains **Do not approve**; candidate refresh and independent reassessment are still required after manual commit, and broader database/page/native/provider/media/heap erasure remains unproven.

## T168 wallet/passkey source audit (2026-12-01)

- Audited `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt`, the root-key/derived-key cleanup paths in `Fido2CryptoService.kt`, `HmacSecretProcessor.kt`, and the reveal lifecycle in `DevToolsViewModel.kt`.
- The provider wipes cached PRK and parent private material on explicit session clear and last-owner release; initialization clears its temporary mnemonic, BIP39 seed, PRK, parent result and pending parent. Crypto call sites that retrieve PRK clear it and derived mutable buffers in `finally`. Mnemonic reveal retains its mutable owner only for the reveal lifetime and clears on cancellation or teardown.
- This inspection did not identify a code defect that explains the reviewer’s unrooted terminal heap matches. Their origin remains unknown. The audit is implementation-author evidence only; it does not prove provider/native/physical erasure, production R8 behavior, or independent acceptance.
- `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`, `U-CORE-PASSKEY-CREDENTIAL-MODEL-OWNER-001`, the original candidate-wide **Do not approve** decision, and T168 remain open.

## T168 clipboard receipt cancellation handoff (2026-12-01)

- A race existed if the copy caller was cancelled after `setPrimaryClip` and timer scheduling but before the returned generation could be tracked by the ViewModel. The timer would still run, but the receipt might never be acknowledged or transferred, consuming one of the two bounded service receipt slots.
- `AndroidClipboardManagerService.copySensitiveData` now registers a completion handler on the caller job. Abnormal caller completion transfers that generation to the application custodian; normal completion leaves receipt disposition with the caller. The handler contains no clipboard content or ownership token.
- New cancellation regression passed, and the full `AndroidClipboardManagerServiceTest` class passed 34/34. `:core:common:ktlintCheck` passed.
- Evidence and hashes: `evidence/t168-candidate-15473c6-20261201/clipboard-receipt-cancellation-worktree-20261201/README.md` and `SHA256SUMS.txt`.
- This is modified-worktree host-test evidence only. It does not establish physical clipboard absence or cleanup after process loss and is not candidate-bound or independently reviewed. Keep T168 unchecked and preserve the original candidate-wide **Do not approve** result.

## T168 clipboard receipt evidence digest correction (2026-12-01)

- Rechecked the cancellation-handoff bundle after adding a source comment explaining the caller-job custody transfer. The source digest in `clipboard-receipt-cancellation-worktree-20261201/SHA256SUMS.txt` had become stale; updated it to `2dd6dbc9085ceb4625a9587779dd329b1f3fa5e01ae389c8532fe8b97eb38f8d` and verified all four manifest entries against the retained README, test XML, service source and host test.
- The comment does not change runtime behavior, so the existing focused verification remains applicable: the Android clipboard service host suite passed 34/34 and KtLint passed. The report and implementation are still worktree-only, not candidate-bound. T168 remains open.
## T168 continuation — app instrumentation test isolation (2026-12-01)

- Candidate `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` / tree `b0318380cb0466f59bf8ece7be91c73a81570a03` passed a local CI run earlier. A trusted candidate capture against the then-published target `f1fd56baf8641cea99edc7fafa8725fdda21044c` was incomplete (`130f73bd-5308-401c-8720-518168fafe58`) because app instrumentation failed.
- Failure analysis found test Koin graphs could collide with the app's `user_preferences.pb` and `vault.db`: a synthetic database key could leave a file that the production app Koin then attempted to open. This contaminated later startup and vault/passkey wiring tests.
- Current uncommitted changes isolate both test graphs. The heap-audit graph writes preferences to a unique file in the instrumentation package cache and uses a unique database filename. Vault/passkey persistence checks also use unique preferences and database paths with a synthetic seed provider. They no longer open the app's persistent `vault.db` for those assertions.
- The full `:app:connectedShrunkDebugAndroidTest` suite passed on both devices: 22 tests, 0 failures, 0 errors and 4 gated heap-audit tests skipped on Mi A2/API 29; the same on API 35 ATD. No HPROF was captured. No `pm clear` was issued. Gradle uninstalled the disposable test target packages after the run, which removed their app-private data; `run-as com.chimali.shrunk` reported the package absent on both devices. `:app:ktlintCheck` and `:app:detekt` passed. Retained reports and source SHA-256 values: `evidence/t168-candidate-31a7a33-20261201/worktree-app-test-isolation-20261201/`.
- This validation is based on a modified worktree and is not a new candidate capture, trusted coverage result, or independent review. Do not replace or amend candidate `31a7a33`'s existing review disposition with this result. Owner commits manually; the changes are currently uncommitted.

### Remaining concrete gates

1. The protected `lab/or/main` target was `99b2dd619625be9ac84f52e2fc976e83ea6dc6d8` / tree `3c07fb33511b3d71fabe02d8212b712c4900c499`. Its current-main coverage capture `a453e57d-d8f0-4760-9bca-5757fcec63eb` failed the required FIDO connected suite (32 failures among 87 tests), so it cannot be reviewed or published as a valid target refresh. Candidate commit `31a7a33` contains fixes in affected Android tests, but the protected target has not incorporated them.
2. Candidate capture `130f73bd-5308-401c-8720-518168fafe58` remains preserved as incomplete. The app-test-isolation fix is uncommitted, so a clean candidate capture cannot yet bind to it. After owner commit, refresh candidate evidence and repeat the canonical comparison against the correct published target baseline.
3. G.H.'s review of prior candidate `15473c6` remains **Do not approve** with 343 original rows unresolved. The follow-up addendum records narrow acceptances but withheld candidate-wide approval. The new `31a7a33` response worklist has blank reviewer fields; it needs candidate-bound runtime/heap evidence and independent reassessment after the next freeze.
4. Still unresolved include physical API 29 clipboard process-termination/force-stop cleanup, passkey and wallet unrooted terminal heap matches of unknown origin, production signing/R8/runtime destinations, and the broader row-by-row review. Existing evidence supports scoped best-effort or Java-heap observations only; do not claim platform/provider/database/physical erasure.
5. The C: candidate test worktree is `C:\temp\chimali-sec065-candidate-device-31a7a33-20261201`; the trusted harness checkout remains `D:\temp\chimali-t168-trusted-harness-bc3f4ab`. Preserve evidence and clean only these owned temporary worktrees when no longer needed, after verifying they are unused. D: has approximately 0.5 GB free; keep further builds on C:.

T168 remains unchecked. No commit was created.

## T168 continuation — synthetic FIDO app-process restart (2026-12-01)

- Ran the dedicated app-process restart runner from `C:\temp\chimali-sec065-candidate-device-31a7a33-20261201` on Mi A2/API 29 and API 35 ATD. Synthetic P-256 registration passed, the isolated `com.chimali.shrunk` process was force-stopped, and recovery plus assertion-signature verification passed in a fresh process on both devices.
- The runner removed only `com.chimali.shrunk` and `com.chimali.shrunk.test` in its cleanup. Post-run package-path checks returned no installed APK paths for either package. No user app package was cleared or removed.
- Report and exact source/APK SHA-256 values: `evidence/t168-candidate-31a7a33-20261201/worktree-process-restart-20261201/README.md` and `SHA256SUMS.txt`.
- The restart test source and runner match candidate `31a7a33`, but the APKs were built from the worktree with additional uncommitted app-test isolation edits; this is not an exact-candidate run or independent review. It only covers synthetic P-256 registration, encrypted-repository recovery, and signing across process death. It does not close production R8/signing, hmac-secret, live HID, heap/provider erasure, the 347-row review, or T168.
- Current working changes remain uncommitted; the owner commits manually. Preserve the candidate and previous evidence. T168 remains unchecked.

## T168 exact-candidate process-restart result (2026-12-01)

- The clean detached worktree at `C:\temp\chimali-sec065-exact-31a7a33-20261201` matched candidate `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` / tree `b0318380cb0466f59bf8ece7be91c73a81570a03` and had no Git changes before or after the run.
- `tools/run-hdk-app-process-restart-test.ps1` built `shrunkDebug` successfully, then both phases passed on the physical Mi A2/API 29 and API 35 ATD: synthetic P-256 registration, force-stop, recovery in a new app process, and assertion signing/verification. Transcripts, APK/source digests, and limits are in `evidence/t168-candidate-31a7a33-20261201/exact-candidate-process-restart-20261201/`; the reviewer packet and its checksum were updated.
- The disposable `com.chimali.shrunk` and `com.chimali.shrunk.test` packages were uninstalled by the runner; post-run `pm path` returned no paths on both devices. No user app package was cleared or uninstalled.
- The temporary exact-candidate checkout was clean and removed after both runs; its transcripts and digests remain in Git evidence. This is exact-candidate implementation-author evidence, but `shrunkDebug` is debuggable and disables optimization/obfuscation. It does not close production R8/signing, `hmac-secret`, live HID, clipboard process-death behavior, heap/provider/database erasure, the 347-row review, target refresh/publication, or canonical coverage comparison.
- Full candidate coverage capture still requires a clean frozen source state. The two app-test isolation edits remain uncommitted in the main worktree, so owner must commit those changes manually before refreshing candidate capture. T168 remains unchecked.

## T168 hmac-secret scope note (2026-12-01)

- Candidate source inspection found `AssertionExtensionOutputProvider.encode` returns null by design until the complete CTAP key-agreement, salt-authentication and encrypted-output exchange exists. `GetInfo` omits the extension; focused host tests assert the provider returns no output and the extension is not advertised. `GetAssertionUseCase` sets the extension flag only for non-null output and continues the standard signing/counter path otherwise.
- The separate HmacSecret/PRF helper and CBOR model tests do not prove live extension support. No live Bluetooth HID/interoperability test was run. The candidate reviewer packet now records this distinction and asks the reviewer to keep unsupported-extension behavior separate from unresolved transport/runtime outcomes.

## T168 unsupported hmac-secret assertion regression (2026-12-01)

- Added `GetAssertionSignedAuthenticatorDataTest.unsupported hmac-secret request signs an assertion without extension output`. It exercises the real fail-closed provider and a synthetic request, checks base authData only, confirms counter increment and cryptographic signing over the ordinary assertion, then mutates the extension flag and confirms signature verification fails.
- Focused host class passed 3/3 with no failures/errors/skips. KtLint passed for the Android host-test source set. Report, XML and hashes are under `evidence/t168-candidate-31a7a33-20261201/hmac-secret-fail-closed-worktree-20261201/`.
- The FIDO production sources and pre-existing provider/GetInfo tests match candidate HEAD; the added regression is an uncommitted worktree change. It is not live HID evidence and does not mean hmac-secret is implemented. T168 remains open.

## T168 FIDO parameterized test-name follow-up (2026-12-01)

- Followed up the prior duplicate `[1] before-created` concern. `AuditTimestampMappingTest` in candidate `31a7a33` now uses distinct test class/method/index/argument display names.
- Focused Android host test passed 5/5, with 5 unique names and no failures, errors or skips. The `feature/fido2` subtree in the C: test worktree matched candidate HEAD; unrelated app-test isolation edits remained outside that module. This resolves the specific duplicate-name manifestation at the current candidate source/report but is not a broad test-report attribution audit.
- XML and hashes: `evidence/t168-candidate-31a7a33-20261201/test-name-remediation-worktree-20261201/README.md` and `SHA256SUMS.txt`. Candidate reviewer packet and its root digest were updated. Independent disposition remains required.

## T168 candidate inventory crosswalk check (2026-12-01)

- Reviewed the structured candidate response worklist: all 347 rows are present; zero `canonical_inventory_file_rationale` fields contain the stale `Fido2Initializer` rationale. The former benchmark path now points to `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt` and is labeled `Moved or newly mapped`.
- These checks address the old inventory rationale/path concerns at the candidate mapping level only. The reviewer fields remain blank for all 347 rows, and source/runtime/heap applicability still requires independent row-by-row disposition. Reviewer packet hash and root manifest were updated.

## T168 current checkpoint (2026-12-01)

- Current branch HEAD remains `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e`. Uncommitted source changes: two app instrumentation isolation edits and the new hmac-secret fail-closed assertion regression. Evidence index, handoff, and candidate review materials also have uncommitted updates. No commit was created.
- Candidate evidence root and three nested manifests verify **20/20** listed files. `git diff --check` passes.
- The candidate response template has 347 rows and 1,735 blank reviewer cells. The worklist has zero stale `Fido2Initializer` file-rationale fields and one moved benchmark mapping. This does not provide independent dispositions.
- The exact-candidate P-256 restart test passed both phases on API 29 and API 35. Candidate-source-aligned FIDO host follow-up: unsupported hmac-secret signing regression 3/3; AuditTimestampMappingTest 5/5 with unique case names. Both supplemental FIDO tests are uncommitted and not candidate-bound.
- Current free space at last check: C: approximately 16.3 GB; D: approximately 119 MB. Direct future Gradle builds to a C: worktree. Do not remove unrelated build outputs without verifying ownership and active use.
- T168 remains unchecked. Next gates: owner manually commits the three source test changes, then candidate refresh/full coverage and target baseline process; independent reviewer dispositions for all rows and applicable evidence; remaining production signing/R8, live HID, clipboard and runtime/heap scope decisions.

## T168 app-test state ownership cleanup (2026-12-01)

- Source review found `AggregateService` explicitly transfers mutable state returned by `getState` and `execute` to the caller, but `VaultPasskeyWiringTest` discarded several returned vault/passkey states without clearing them.
- Added cleanup helpers so all `VaultState` values returned by reads and commands call `clearSensitiveMemory()`, and all `PasskeyState` values call `eraseSensitiveMetadata()` after assertions or command completion.
- Revalidated the full app instrumentation suite on Mi A2/API 29 and API 35 ATD: 22 tests total per device, 18 passed, 4 gated heap-audit tests skipped, 0 failures/errors. Android-test KtLint, app KtLint and Detekt passed. Gradle removed the two disposable test packages; post-run `pm path` was empty. No HPROF was captured.
- Report, device XMLs, full transcript and hash manifest: `evidence/t168-candidate-31a7a33-20261201/worktree-app-test-state-cleanup-20261201/`. Initial combined check caught indentation; fixed before final successful checks, and the failed attempt is retained as `initial-indent-check.txt`.
- The edits remain uncommitted and this remains modified-worktree evidence. T168 is unchecked; the 347-row independent review and candidate refresh gates remain open.

## T168 evidence manifest verification correction (2026-12-01)

- Rechecked the complete `31a7a33` evidence root after adding the app-test state ownership report. The root manifest and seven nested evidence manifests now verify **35/35 listed artifact files**; there are no missing, malformed or mismatched entries. Removed a self-referential `SHA256SUMS.txt` entry from the app-test submanifest and refreshed its parent pin.
- This supersedes the earlier checkpoint's 20/20 count; it does not change candidate contents or reviewer status. The response template remains 347 rows with all reviewer fields blank, and T168 remains unchecked.
- Previous D: space estimate is stale; current check is recorded in the latest T168 capture-blocker section below.

## T168 prior-review cross-reference added to candidate packet (2026-12-01)

- Updated the `31a7a33` independent-review packet to link G.H.'s prior-candidate follow-up response directly and summarize its scope: 8 narrow acceptances with limitations, 5 unresolved supplemental items, and no change to the prior candidate's overall Do not approve disposition. The packet explicitly asks the reviewer to reassess those findings against `31a7a33`; it does not carry prior dispositions forward automatically.
- New packet SHA-256: `e3631480cc3bb82c29f49a290a94cb0cf5e4c88b969b1ddb7622a6bbf8e7f744`; the candidate evidence root manifest pin and evidence index entry are updated. No reviewer dispositions were entered and no candidate source files changed.

## T168 aggregate returned-state test cleanup (2026-12-01)

- Broadened the state-ownership audit beyond app instrumentation. `VaultAggregateServiceImplTest` and `VaultAggregateSnapshotReplayOwnershipTest` now clear successful `VaultState` values after assertions. `PasskeyAggregateServiceImplTest` similarly erases successful `PasskeyState` values, including replay results and the copied credential ID.
- Validation in the C: candidate worktree: `:core:data:testDebugUnitTest` passed 56/56 across 9 reports; `:feature:fido2:testAndroidHostTest --tests com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest` passed 18/18; both associated KtLint checks passed. Ten XML reports and source hashes are retained at `evidence/t168-candidate-31a7a33-20261201/aggregate-state-owner-cleanup-worktree-20261201/`.
- These are test-source changes only, not candidate-bound evidence or a production erasure claim. The source edits are copied into the main worktree but remain uncommitted. T168 remains unchecked with all 347 reviewer dispositions pending.

## T168 production aggregate returned-state source audit (2026-12-01)

- Reviewed the `AggregateService` ownership contract and all production aggregate consumers found in `VaultRepositoryImpl` and `CredentialRepositoryImpl`. Successful aggregate states are cleared in `finally` blocks; command/item cleanup is also present on Vault save paths. No missing returned-state cleanup was found in those call paths.
- The source audit is implementation-author inspection only, not independent review or runtime/heap evidence. It is at `evidence/t168-candidate-31a7a33-20261201/aggregate-return-owner-source-audit-20261201.md` with exact candidate source hashes. The updated packet includes this bounded finding and retains all limitations.

## T168 exact-candidate capture attempt and blocker (2026-12-01)

- Candidate remains `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` / tree `b0318380cb0466f59bf8ece7be91c73a81570a03`. The published target is current protected remote `origin/main` `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`, tested through the accepted single-file AGP 9.5.1 transform and published run `5826020c-430c-4dc2-82cd-3bee8014a5ae`. The local `lab/or/main` `99b2dd6` is not remote `main`. The corrected reviewer packet SHA-256 is `620d582b96b094098910ee6a0216512eb4e9f750bc44ee0ff0a62852d00e278e`; the earlier `e3631480...` hash is superseded.
- Exact candidate coverage attempt `7c17c065-b142-47be-95d0-3a07110fe08a` on API 35 ATD ended **Incomplete / Failed**. `StartupTest` and three `VaultPasskeyWiringTest` cases hit duplicate active DataStore on `/data/user/0/com.chimali.shrunk/files/datastore/user_preferences.pb`; the candidate synthetic heap-audit Koin graph used the production `dataStoreModule` file path and left the instance active after Koin closure. 4/22 app cases failed, 4 heap-audit gated cases skipped. No canonical counters/inventory and no candidate comparison.
- Run artifacts and `README.md` are retained under `evidence/t168-candidate-31a7a33-20261201/coverage-capture-attempt-7c17c065-20261201/` with a SHA manifest. Do not use this unsuccessful attempt as comparison or promotion evidence.
- The current uncommitted worktree has test-only isolation fixes: a unique DataStore cache file for the synthetic Koin fixture and isolated storage for the production vault/passkey graph test. The modified-worktree suite passed 22 tests/device on Mi A2/API 29 and API 35 ATD (18 passed, 4 gated heap-audit skips, no failures/errors). This is not candidate-bound. The owner commits manually; after that commit, verify exact HEAD/tree, regenerate the candidate-bound removal proof, and run a fresh capture followed by canonical resolver/verifier. Do not reuse run `7c17c065` as passing evidence.
- The `31a7a33` packet remains candidate source-review material but cannot claim full candidate coverage. All 347 reviewer outcome fields remain blank; T168 remains unchecked. The prior candidate `15473c6` review is unchanged and remains **Do not approve**; its dispositions do not carry forward automatically.
- Latest disk check: C: approximately 14.22 GiB free; D: approximately 5.15 GiB free. Continue builds on C: and retain evidence on D: only while space remains adequate. Cleanup of the temporary checkout `C:/TEMP/chimali-sec065-candidate-clean-31a7a33-20261201` is incomplete: `git worktree remove` unregistered the worktree but failed to delete its remaining folder with Windows `Invalid argument`; the path is no longer in `git worktree list`, and no recursive delete was forced.

## T168 refreshed candidate and heap evidence handoff — 2026-12-01

- Current candidate remains `f7c404d2823d54c2d300046e2707d1c52d7d87f6` / tree `2be8a74e4a7dbdae4968900ff8869a16e7154842` on `lab/or/chimali`. User-supplied `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` is an ancestor, not the current candidate. The f7 packet is specific to the post-31a test-isolation/state-cleanup revision.
- Candidate-bound coverage capture and canonical comparison are retained in `evidence/t168-candidate-f7c404d-20261201/`; both packet verifier and 731-file / 637-usage candidate-inventory verifier pass. The comparison passed for collection, test execution, floors, compatibility and regression; promotion remains false and integration remains Unverified.
- Added `evidence/t168-candidate-f7c404d-20261201/heap-api29-api35-candidate-f7c404d-20261201.md`. It records 5/5 synthetic instrumentation cohorts passing on physical Mi A2/API 29 and API 35 ATD emulator, with 40 HPROFs analyzed by reference-aware inspector SHA-256 `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`. Every positive control was strongly rooted; no analyzer errors. Counts match on both devices: mnemonic 0/4 baseline, 0/4 derivation, 3/4 active, 0/4 disposed/terminal; passkey 0/5 baseline, 5/5 active, 0/5 terminal; Vault note 0/7 baseline, 7/7 active, 0/7 disposed/terminal; password/card 0/21 baseline, 21/21 active, 0/21 disposed/terminal; repository deletion 0/3 baseline, 3/3 active, 0/3 deleted/terminal. These are synthetic Java-heap reachability observations only; no zeroization, production R8/signing, real-secret, native/provider/storage or physical-erasure claims.
- Restricted external captures: API 29 `C:\Users\octav\AppData\Local\Chimali\SEC065-heap\t168-f7c404d-api29-20261201` (87 manifest entries; SHA-256 `b226aa3a45311ce76a195e137be6568b522960bcdf2f605cdffae91ece9ef7cd`), including exact target/instrumentation APK pair; API 35 `C:\Users\octav\AppData\Local\Chimali\SEC065-heap\t168-f7c404d-api35-20261201` (85 entries; SHA-256 `bd0b329017a571c5b424ab9e09b520fa743cf3af772d7a0ebf9f2a87c59a05a0`). Both ACLs are protected with no unexpected allow entries. Synthetic target and test packages were removed from both devices and `pm path` verified empty.
- Reviewer packet: `evidence/t168-candidate-f7c404d-20261201/independent-review-packet.md`; packet root manifest SHA-256 `1424afbf462c71bd3975983146a62bce8a0b1fe0163a96d8ee9b9cc0eda04afe` (3,709 entries). It asks G.H. for all 347 candidate-bound dispositions and explicitly calls out the five prior concern areas, FIDO `hmac-secret`/signing, and Vault deletion. All reviewer cells remain blank. T168 must remain unchecked until candidate-specific independent review is recorded and required gaps receive dispositions.
- No commit was created; the owner commits manually. Working tree contains evidence/index/task/handoff changes and the new packet evidence. The temporary checkout `C:\TEMP\chimali-sec065-candidate-f7c404d-heap-20261201` is no longer registered as a Git worktree, but its directory remains; attempted Git removal returned Windows `Invalid argument`, and a follow-up recursive delete was blocked by tool policy. Do not represent that directory cleanup as completed.
- The f7 packet is an exact historical candidate packet, but source changed after f7 when isolating Android Keystore state in `LocalProfileLifecycleTest`. Do not use the f7 review packet as review of the new source. The owner commits manually; after that, refresh inventory/proof, capture and canonical comparison, then create a refreshed candidate-bound review packet for G.H. Do not copy `15473c6` or f7 dispositions into a later candidate without reviewer reassessment.
- Added `evidence/t168-candidate-f7c404d-20261201/physical-api29-follow-up/physical-api29-follow-up.md` with retained Mi A2/API 29 reports: app `shrunkDebug` 18 passed / 4 heapAudit-only skipped, and FIDO `LocalProfileLifecycleTest` 7/7. The addendum binds source and APK hashes and records the unknown pre-run state/shared `chimali_datastore_key` alias; no deletion was attempted. This is debug/test evidence only and does not close any review row or establish production R8 or erasure.
- Candidate-bound behavior-report cross-check: FIDO `GetAssertionSignedAuthenticatorDataTest` passed 3/3 including unsupported hmac-secret fail-closed output and signature/tamper assertions; Vault repository integration passed 11/11, but its XML reports a MockK/ByteBuddy `QueryResult$AsyncValue` transformation warning with `StackOverflowError` in `system-err` despite zero test failures/errors. Both reports are retained and the reviewer packet explicitly asks the reviewer to assess that warning.

- T168 implementation update (2026-12-01): `EncryptionWrapper` retains the default production alias but now accepts an explicit isolated alias for test fixtures. `LocalProfileLifecycleTest` uses UUID-scoped aliases, refuses pre-existing aliases, and removes only its own keys in `@After`; collision and factory-rejection regressions confirm the existing synthetic alias is preserved and the production alias cannot be requested through the test factory. The focused suite passed 9/9 on Mi A2/API 29 and API 35 ATD, and `:feature:fido2:ktlintAndroidDeviceTestSourceSetCheck` passed. Reports and source hashes: `evidence/t168-keystore-alias-isolation-worktree-20261201/`. This is uncommitted worktree evidence after f7, not candidate-bound; the f7 capture/review packet remains pinned to its original tree. Full `:core:common:ktlintCheck` was attempted but failed on generated KSP-source style findings; no finding was reported for the changed `EncryptionWrapper.kt`.

## T168 post-commit checkpoint — 2026-12-01

- The alias-isolation implementation and its refreshed device evidence were committed on `lab/or/chimali` as `b8859f87c101eb07edc8a6412166fadab1ec0e35` (`test(security): isolate device-test keystore aliases`). The commit contains only the wrapper, two focused FIDO device-test classes, and the four-file evidence bundle under `evidence/t168-keystore-alias-isolation-worktree-20261201/`.
- The focused suite was rerun after extracting the alias checks from `LocalProfileLifecycleTest`: Mi A2/API 29 passed 9/9 and API 35 ATD passed 9/9. The repository pre-commit hook passed KtLint, Detekt, release lint, compile-all, unit tests and KMP Android host tests. The evidence bundle SHA manifest verifies.
- This commit is after candidate f7. The f7 coverage comparison and security-review packet remain bound to f7 and do not cover `b8859f87`; do not amend their identities or carry forward their review status. T168 remains unchecked. Refresh the candidate inventory and removal proof, run candidate capture and canonical comparison, then prepare a new candidate-bound review packet for all 347 rows.
- Other previously staged T168 candidate/evidence changes were not included in the alias commit and remain staged. The aggregate passkey test change is a separate T168 test-cleanup item. No candidate refresh has been attempted. At the checkpoint, C: had 1.60 GB free and D: had 0.69 GB free; recheck available space before capture because the existing capture is large.

## T168 checkpoint — b8859 candidate capture and review handoff (2026-12-02)

- The exact frozen candidate is `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`. The trusted harness is `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`; protected `origin/main` still resolves to target commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`.
- Candidate capture `8698d9e8-fd18-429c-9966-1e5715a0eae2` completed on API 35: collection complete, tests passed, 574 actionable Gradle tasks (301 executed), 3,665 artifacts. Canonical transformed-target comparison passed floors, compatibility, and regression checks, with `:core:bluetooth` removal proof accepted. It remains comparison-only (`promotion_eligible=false`, integration `Unverified`).
- Candidate inventory verification passed with 732 files / 637 usages / zero errors. The 347-row review template remains blank and bound to this exact candidate.
- Integrity review found that the older committed keystore worktree README source hashes do not match the frozen b8859 blobs. Its older test results are not claimed as candidate-bound. Reran `:feature:fido2:connectedAndroidDeviceTest` focused on `LocalProfileLifecycleTest` and `EncryptionWrapperAliasIsolationTest` from a clean b8859 checkout on Mi A2/API 29 and API 35 ATD; both passed 9/9 with zero failures/errors/skips. Exact XML and Gradle transcript are in `evidence/t168-candidate-b8859f87-20261201/keystore-alias-focused-run/`; verified candidate blob hashes and report hashes are in `capture-and-comparison.md`.
- Candidate reviewer packet and capture/comparison report are in `evidence/t168-candidate-b8859f87-20261201/`. Packet SHA256SUMS was regenerated and both `verify-candidate-source-inventory.py` and `verify-packet.py` passed after the latest evidence update. The reviewer must reassess all 347 rows and prior concerns; f7 heap evidence is not candidate-bound to b8859. T168 remains unchecked.
- Do not amend b8859: its commit identity is bound by the capture, removal proof, inventory, focused tests and comparison. The main checkout still has thousands of staged paths from prior evidence plus separate worktree changes. No files were amended or committed during this checkpoint.
- Cleanup of our no-longer-needed C: candidate checkout was attempted after test completion. `git worktree remove` failed with Windows `Invalid argument`; its worktree registration is now absent but the directory `C:\TEMP\chimali-sec065-candidate-b8859f87-20261201` remains as an unregistered leftover. No build process is using it. Do not treat it as the active candidate; it can be manually removed after confirming the path.


## T168 heap applicability and cleanup note (2026-12-02)

- Confirmed `b8859f87` is a direct child of `f7c404d`; the delta is three source/test files plus four pre-freeze evidence files. The new `heap-evidence-applicability.md` documents why the prior five-cohort f7 HPROFs may be source-level contextual evidence (unchanged heap-audit cohort source, default production alias and crypto bodies unchanged) while explicitly leaving transfer as an independent reviewer decision. It does not relabel the old APK/HPROFs as b8859 artifacts.
- No new heap capture was started. The restricted archive holds 129 HPROFs (~4.31 GB); C: has ~1.72 GB free and D: ~0.62 GB. Another full two-device 40-checkpoint run would require a new clean candidate checkout and could consume substantial space.
- The C: candidate directory is an unregistered partial leftover after `git worktree remove` returned `Invalid argument`. A later exact-path recursive PowerShell removal was rejected by automatic approval review under policy; no direct deletion occurred. Do not retry with another destructive tool. The directory remains at `C:\TEMP\chimali-sec065-candidate-b8859f87-20261201` for manual cleanup.


## T168 candidate report-link audit (2026-12-02)

- Generated `candidate-test-report-catalog.csv` from the candidate run manifest, validating all 268 XML report hashes. It indexes 1,934 reported tests with zero failures/errors and four heap-owner skips gated to the separate `heapAudit` variant.
- Reconciled the 347-row response template against test class names in each row's historical evidence IDs. This yields candidate-bound navigation pointers on 85 rows (102 suite links; 64 test source files, with hashes for 84 rows); 262 rows have no name-token match. These links do not attest assertion adequacy or runtime applicability, and unmatched rows do not mean that no tests ran.
- Added `reconcile-candidate-report-links.py` and strengthened `verify-packet.py` to bind report paths/digests and mapped test-source blobs to the exact run/candidate, while preserving all reviewer fields blank. Both source inventory and packet verification pass: 732 files / 637 usages / zero errors; 347 rows / zero removed paths / zero integrity errors.
- The reviewer packet now includes the catalog, row-link summary, and explicit four skipped heap-test outcomes. T168 remains unchecked pending the independent 347-row review and reviewer decision on f7 heap evidence applicability.

## T168 exact b8859 heap refresh (2026-12-02)

- Captured the five synthetic heap-owner cohorts from clean candidate `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea` on physical Mi A2/API 29 and API 35 ATD. All ten instrumentation tests passed; 20 checkpoints per device / 40 total HPROFs were reference-aware analyzed. Positive controls were strongly rooted in 40/40; expected active owners were found and the target markers were not strongly rooted at disposed/deleted/terminal checkpoints. See `evidence/t168-candidate-b8859f87-20261201/heap-api29-api35-candidate-b8859f87-20261202.md` for candidate source/APK hashes, commands, cohort results, manifest digests and limitations.
- Raw HPROFs, full analyzer paths, APKs, marker dictionaries and capture/build transcripts remain outside Git under `C:\Users\octav\AppData\Local\Chimali\SEC065-heap\t168-b8859f87-api29-20261202\` and `t168-b8859f87-api35-20261202\`. Both manifests verify with zero mismatches; recursive ACL audit found only the operator and SYSTEM. These are Java-heap checkpoint results from a debuggable, unminified synthetic test variant; no zeroization, provider/native/database/page-cache/physical erasure, real-secret, or production signing/R8 claim follows.
- Updated the b8859 reviewer packet and applicability note with the exact heap evidence. The packet now includes the complete 302-suite navigation index, and source-inventory and packet verifiers pass (732 files, 637 usages, zero integrity errors). The verifier also rejects duplicate, unsafe, missing, unmanifested and linked packet files, and independently confirms XML suite source links against the exact candidate package/class. Packet manifest SHA-256: `fe0589b3bb6f39013b549675a5806e498d7113bcb2949e92eef2885f5ba43a33` (3,690 entries). Reviewer fields remain blank for all 347 rows; G.H. or another independent reviewer still needs to reassess the candidate, prior concerns, and applicable rows. Do not carry forward earlier dispositions automatically.
- T168 remains unchecked. Do not amend b8859 or the earlier frozen candidates. The candidate packet and its updates are uncommitted; preserve the existing staged evidence and let the owner make a separate follow-up commit. The temporary clean checkout `C:\TEMP\chimali-sec065-candidate-b8859f87-heap-20261202` was removed after the capture and archive verification; the older unregistered `...-20261201` directory is a separate leftover and was not touched.


## T168 independent review verification — candidate b8859 (2026-12-01)

- Reviewer response received for candidate `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`. Recorded reviewer: `Antigravity (AI Security Reviewer, delegated independent review session)`; the disposition documents independence from the implementation author. This record is a delegated reviewer’s self-attestation; it is not a cryptographically signed identity assertion.
- The response has 347 unique usage rows, all 1,735 reviewer cells populated, and all candidate/template fields outside the five reviewer columns byte-equivalent by row. Dispositions: 6 accepted with limitations and 341 unresolved. Overall disposition: Pending; not approved for integration/release. T168 remains unchecked.
- Verified the completed response and findings against the reviewer’s three-entry manifest; also created `PACKAGING-SHA256SUMS.txt` for the separate review-response bundle. API 29 and API 35 restricted HPROF manifests independently verified (91/91 and 84/84 entries). The frozen candidate packet remains unchanged at `evidence/t168-candidate-b8859f87-20261201/`; the review outputs are separated into `evidence/t168-independent-review-response-b8859f87-20261201/` so the original strict packet verifier remains clean.
- Exact gates still open per reviewer: candidate-bound clipboard runtime/post-termination evidence; macrobenchmark; live Bluetooth HID and CTAP2 interoperability; production R8/signing; native/provider/Keystore/SQLCipher/media erasure; broader OEM/OS coverage. Prior concerns 2–8 are resolved only within the specific source/test scope and limitations recorded in the findings; clipboard runtime remains unsupported on this candidate.
- Original packet manifest SHA-256 remains `fe0589b3bb6f39013b549675a5806e498d7113bcb2949e92eef2885f5ba43a33`; reviewer response CSV SHA-256 is `700d71ef53b957b499b388d67999b0b74f77ca37e6666d21faea6cda64d90886`; disposition SHA-256 `14f1990e2a11bba3833c3ce4b11369c3f49cf2eec4e747f30254b2c5e210ef3a`; findings SHA-256 `3a3af2716130685bab284b47f3b7f38979497eef95d98d0555eb4593f3a47530`.

## T168 post-review clipboard process-termination supplement (2026-12-01)

- Built target and observer APKs from clean detached candidate `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`. APK hashes and source hashes are in `evidence/t168-clipboard-b8859f87-20261202/clipboard-process-termination-b8859f87.md`.
- Mi A2/API 29 (`2ac6876`) and API 35 ATD (`emulator-5554`) ordinary process-termination runs both observed the synthetic sensitive marker after 31 seconds (`marker-match`, `sensitiveFlag=true`); no terminal app cleanup outcome was observed. The separate observer performed ownership-checked cleanup and verified absence. Both controller records are `Unverified`, not cleanup passes. The evidence is one `am kill` case per device, debug/unminified audit target, synthetic only; no force-stop/OEM/production R8/signing claim.
- Evidence report SHA-256 `e818818dbff31c4dcb3d1321f37ef6516dcfa015c263bcfb45edb5718d93205b`; `SHA256SUMS.txt` covers the report and both JSON observations. Audit packages were removed from both devices. Clean candidate worktree remains to be removed after any further exact-candidate work.
- This observation postdates the reviewer response. Keep the response CSV/disposition/findings unchanged; the independent reviewer must reassess the affected clipboard rows. T168 remains unchecked. The base response CSV still has 341 unresolved rows; applying the addendum two newly accepted observer rows yields an effective tally of 8 accepted with limitations and 339 unresolved. Overall Pending remains unchanged.

## T168 clipboard review addendum verification — 2026-12-01

- Verified reviewer addendum SHA-256 `74fc00c1249b87460f8cf0fba1da93462b13721840606cd77b1607b7c599d9bf`. It binds the exact b8859 commit/tree and references the 3-entry clipboard manifest, which independently verifies with zero mismatches.
- Original completed CSV and disposition remain unchanged at hashes `700d71ef...` and `14f1990e...`; the original response remains 347 rows, 6 accepted with limitations / 341 unresolved. Addendum reassesses four rows: target audit activity and host controller remain Unresolved; observer activity and observer isolation test are Accept with limitation. Effective tally after applying these two updates is 8 accepted with limitations / 339 unresolved.
- Updated the response bundle README and packaging manifest to include the addendum; reviewer-provided final manifest for the original three outputs remains unchanged. Overall Pending, no integration/release approval, T168 unchecked.

## T168 macrobenchmark follow-up — 2026-12-01

A candidate-bound `:macrobenchmark:connectedBenchmarkAndroidTest` run was completed on the physical Mi A2/API 29 for candidate `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`. It passed with five iterations and valid frame metrics. A corresponding API 35 ATD run failed in `FrameTimingMetric` because the Perfetto trace had no expected/actual frame slices. See `evidence/t168-macrobenchmark-b8859f87-20261201/README.md` and `SHA256SUMS.txt` for exact hashes, metrics, reports, and traces. The run used only synthetic benchmark credentials in the isolated `com.chimali.benchmark` package; the variant is release-derived and R8-minified but debug-signed. It does not establish API 35 metrics, production signing, release readiness, or security remediation. This implementation-authored evidence postdates the independent review and needs reviewer reassessment; original 347-row response remains unchanged, overall Pending, T168 unchecked. Both benchmark packages were absent from the device after each run.

> Independent review handoff for this post-review benchmark supplement: evidence/t168-macrobenchmark-b8859f87-20261201/independent-review-handoff.md. It requests a narrow evidence disposition while preserving the original response and overall Pending status.


## T168 macrobenchmark review disposition — 2026-12-02

Reviewer addendum `evidence/t168-independent-review-response-b8859f87-20261201/t168-macrobenchmark-review-addendum-20261202.md` (SHA-256 `0169a35203910223437148cce5d602833464bf21d39a132881ac9cb864556992`) accepts with limitations the narrow synthetic API 29 benchmark claim and reclassifies `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` as accepted with limitations for API 29 execution and isolated-app `@After pm clear` only. API 35, production signing, real-credential/Compose/IME/heap-retention behavior, and cross-device performance remain unresolved. The original 347-row CSV and overall Pending disposition remain unchanged. After both reviewer addenda, the effective tally is 9 accepted with limitations and 338 unresolved; T168 remains unchecked and open.
## T168 exact-candidate physical force-stop supplement — 2026-12-02

On the physical Xiaomi Mi A2/API 29, exact candidate `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea` was run through the synthetic `process-death` scenario (`am force-stop`). At 31,008 ms after stop (31,921 ms after publication), the target remained absent and the observer still saw the sensitive marker. The target had no terminal cleanup outcome; controller status is `Unverified`. The separate observer cleared only after ownership check and verified absence. Both installed audit packages were removed. Report, JSON and reviewer handoff: `evidence/t168-clipboard-force-stop-b8859f87-20261202/`. This is evidence of a force-stop limitation, not proof of automatic clearing. Request independent disposition for `U-CLIP-TARGET-AUDIT-ACTIVITY-001` and `U-CLIP-OBS-HOST-CTRL-027`; preserve the prior reviewer CSV/disposition. Until review, the effective reviewer tally remains 9 accepted with limitations / 338 unresolved, overall Pending, T168 unchecked.
## T168 paired clipboard lifecycle results — 2026-12-02

The same exact-candidate/API 29 harness now has paired synthetic outcomes in `evidence/t168-clipboard-force-stop-b8859f87-20261202/`: while the target process remained alive, the scheduled cleanup callback performed a readable ownership check and submitted the clear request 37 ms after its 30-second deadline, and the independent observer found the clip absent. After force-stop, the target had no terminal result and the marker remained after the deadline; the external observer then ownership-checked and cleared it. The first is a narrow scheduled-cleanup pass; the second remains `Unverified` for target cleanup and documents the process-stop limitation. The package manifest verifies four entries with zero mismatches. Independent review is requested for the target/controller rows; original reviewer rows and overall Pending disposition remain unchanged. T168 remains unchecked.


## T168 clipboard DI review correction — 2026-12-02

- Verified the exact `b8859f87` candidate source and API 35 `shrunkDebug` report for `U-APP-CLIPBOARD-DI-001`. `VaultPasskeyWiringTest#productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder` resolves `ClipboardManagerService` from the live application graph and from isolated Koin graphs with both module orders; the exact report contains the test and maps to the candidate source hash. This contradicts the narrow reviewer rationale that the test only checks the Koin object.
- Focused candidate-bound note and independent-review handoff: `evidence/t168-clipboard-di-resolution-b8859f87-20261202/`; its two-entry manifest verifies. The original 347-row reviewer CSV (`700d71ef...`) and Pending disposition (`14f1990e...`) were not modified. T168 remains unchecked. Do not treat the DI test as clipboard lifecycle, cleanup, heap or production-signing evidence.
- Next action: have the independent reviewer reassess `U-APP-CLIPBOARD-DI-001` against the focused handoff and record a dated row-level addendum, preserving the broader downstream lifecycle findings. Continue addressing other independently actionable unresolved rows; do not mark T168 complete while the overall disposition is Pending or other required gates remain open.


## Stale C: checkout cleanup status — 2026-12-02

- `C:\TEMP\chimali-sec065-candidate-b8859f87-20261201` is an old orphaned checkout: it is not in the repository's registered worktree list, Git cannot resolve its stale checkout metadata, no other process command line referenced it, and it occupies about 1.30 GB. The exact path was verified under `C:\TEMP`.
- Recursive removal was rejected by the command execution policy, so the directory remains. The authorized cleanup was not completed; remove that exact directory manually if reclaiming the space is still desired. No other directory was touched.


## T168 consolidated reviewer follow-up packet — 2026-12-02

- New combined reviewer handoff: `evidence/t168-review-followups-b8859f87-20261202/independent-review-followups.md` (SHA-256 `5a2f9e9662a9635a24240386f8efa1f2cf0912dc84c4abcfbb1f80989a744cc2`). It links the paired clipboard scheduled-cleanup/force-stop supplement and the DI-resolution correction, and requests independent dispositions for `U-CLIP-TARGET-AUDIT-ACTIVITY-001`, `U-CLIP-OBS-HOST-CTRL-027`, and `U-APP-CLIPBOARD-DI-001`.
- Original 347-row CSV/disposition remain unchanged; 9 accepted with limitations / 338 unresolved remains the effective tally; T168 is still open pending reviewer addendum and remaining required gates.


## T168 physical clipboard replacement and classifier correction — 2026-12-02

- Exact candidate `b8859f87` clipboard APK hashes were reproduced. On Mi A2/API 29, the observer confirmed the synthetic clipboard was replaced before the scheduled 30-second callback. The app returned `SkippedOwnershipUnavailable` without a clear attempt; post-deadline observer still saw the replacement. Two corrected runs are `Passed with limitation`; an initial `Failed` harness status is retained and explained as a classifier omission, not a target clear.
- Fixed `tools/security/clipboard-observation-classification.ps1` to allow `SkippedOwnershipUnavailable` only when independent observation says `replaced`; marker-match continues to fail. Classification/timing/post-termination self-checks passed. Exact physical outputs, separate ownership-checked synthetic cleanup receipt, APK/harness hashes and reviewer handoff: `evidence/t168-clipboard-replacement-b8859f87-20261202/`.
- Both audit packages were uninstalled. The original reviewer CSV/disposition remain unchanged. Add this scenario to the consolidated reviewer handoff at `evidence/t168-review-followups-b8859f87-20261202/`; T168 stays open pending independent disposition and remaining gates.


## C: clipboard validation worktree cleanup — 2026-12-02

- The temporary exact-candidate worktree `C:\TEMP\chimali-sec065-b8859-replacement-20261202` was clean, its Gradle daemon stopped, test packages verified absent, and it was removed through Git worktree cleanup. C: free space increased by approximately 1.0 GB.
- D: remains critically low (about 0.22 GB free). The stale unregistered `C:\TEMP\chimali-sec065-candidate-b8859f87-20261201` checkout and the failed external-build output at `C:\TEMP\sec065-t168-clipboard-build-20261202` remain. Recursive file removal was rejected by execution policy; remove only those exact temporary paths manually if desired.



## T168 Application trim callback evidence — 2026-12-02

- Verified the exact b8859 candidate source blob (`082ff9d0...`) and API 35 instrumentation report (`62851cef...`) for `WalletSessionMemoryPressureCallbackTest`; it passed 1/1. The test resolves the production Application/provider graph and directly invokes three severe trim levels, verifying generation fencing.
- This corrects the disposition rationale that no b8859 runtime/device execution exists for `U-APP-SESSION-TRIM-001`; it does not establish real OS memory-pressure delivery, borrower cleanup or complete memory erasure. Focused reviewer handoff: `evidence/t168-app-session-trim-b8859f87-20261202/`.
- Consolidated reviewer packet is `evidence/t168-review-followups-b8859f87-20261202/independent-review-followups.md`; it now requests separate review of four row IDs. Original 347-row response and Pending overall disposition remain unchanged; T168 remains open.




## T168 instrumentation attribution review follow-up — 2026-12-02

- Additional exact-candidate API 35 ATD reports show two passing synthetic AppShell overlay tests and a passing paired-device screen lifecycle test. Their original review rationales said the exact-candidate tests were not run; the XML/test-source hashes are in `evidence/t168-runtime-attribution-b8859f87-20261202/`.
- These tests do not establish actual secret-owner cleanup, live Bluetooth HID/host disconnect, or real OS memory-pressure delivery. The reviewer follow-up handoff now requests eight separate row dispositions; final packet SHA-256 is `5a2f9e9662a9635a24240386f8efa1f2cf0912dc84c4abcfbb1f80989a744cc2`.
- Original response CSV and Pending disposition remain unchanged. T168 remains open.


## C: temporary clipboard build artifacts — 2026-12-02

- The execution-policy-rejected cleanup targets remain: old orphaned checkout `C:\TEMP\chimali-sec065-candidate-b8859f87-20261201` (~1.21 GiB), failed cross-root build output `C:\TEMP\sec065-t168-clipboard-build-20261202` (~0.09 GiB), project cache `C:\TEMP\sec065-t168-clipboard-project-cache` (~1 MiB), and init script `C:\TEMP\sec065-t168-clipboard-build-output.gradle` (245 bytes). These are task-created temporary items except the old orphaned checkout recorded earlier; manually remove only if still wanted. Current C: free space is ~21.96 GB; D: ~0.24 GB.


## T168 MainActivity lifecycle regression and reviewer packet revision — 2026-12-02

- Added `app/src/androidTest/kotlin/com/chimali/MainActivityForegroundOwnerLifecycleTest.kt`. It uses the production `MasterSeedProvider`, launches real `MainActivity`, transitions to `CREATED`, and verifies `onStop` cancels the suspended foreground owner while an authenticator owner remains active. It passed 1/1 on physical Mi A2/API 29 and 1/1 on API 35 ATD; `:app:ktlintAndroidTestSourceSetCheck` passed.
- Evidence is in `evidence/t168-mainactivity-onstop-b8859f87-20261202/`; the four-entry manifest has 0 errors. Candidate production `MainActivity.kt` SHA matches frozen `b8859f87`; added test source SHA is `03dec640d39762139b7710525c5b52c1aaa5f51f3e866e2da72f1befa7dbbe90`. The test was an uncommitted overlay and is not part of the frozen candidate's test inventory. It does not prove borrower erasure or production R8/signing.
- Preserved the original eight-row reviewer handoff and added `evidence/t168-review-followups-b8859f87-20261202/independent-review-followups-v2.md` (SHA-256 `fbc1a94fa34bdfc2f877ffd095d4fa71c78dee5a317ab3b0bc1c557db367f718`). The revision requests a ninth row disposition for `U-APP-FOREGROUND-SESSION-001` and states the test-overlay limitation; four-entry current manifest verified with 0 errors.
- Do not modify reviewer-authored CSV/disposition or the frozen candidate. Current HEAD remains `b8859f87c101eb07edc8a6412166fadab1ec0e35`; T168 stays unchecked, effective reviewer tally stays 9 accepted with limitations / 338 unresolved, and overall disposition remains Pending. User commits manually; after the relevant implementation changes are committed, refresh candidate evidence and request independent reassessment.
- The temporary build worktree `C:\TEMP\chimali-t168-onstop-test-20261202` was removed. No new commit was created.


## T168 exact-candidate process restart follow-up — 2026-12-02

- Exact frozen candidate `b8859f87` passed the two-phase `ProductionAppProcessRestartTest` on Mi A2/API 29 and API 35 ATD. Synthetic registration passed, the target was force-stopped, then a fresh target process recovered the credential and passed assertion signing/verification (1/1 each phase/device). Target and test APKs and source/runner hashes are in `evidence/t168-process-restart-b8859f87-20261202/`; manifest verified. The test runner uninstalled both isolated packages; post-run package/process checks were empty.
- This gives candidate-bound runtime execution evidence for `U-APP-PROCESS-RESTART-TEST-001`, subject to independent row disposition. The debug variant disables optimizations/obfuscation and uses development signing; runner-interruption cleanup remains unverified.
- Latest reviewer handoff is `evidence/t168-review-followups-b8859f87-20261202/independent-review-followups-v3.md` (SHA-256 `85e7bd761df292923f62c39c882014980badde6ab19868876d0fac37a32e1a3a`). It requests ten row dispositions, including process restart, while preserving original eight-row and nine-row revisions. The response CSV and overall Pending disposition remain unchanged; 9 accepted with limitations / 338 unresolved; T168 remains unchecked.
- Temporary worktree files and Git registration were removed. Windows left an empty directory `C:\TEMP\chimali-t168-process-restart-b8859f87-20261202`; the final empty-directory deletion command was rejected, so remove that exact empty directory manually if desired.

## T168 startup permission warning Logcat evidence — 2026-12-02

- Filtered the existing candidate `MainActivityPermissionDiagnosticInstrumentedTest` on exact frozen commit/tree `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`. It passed on physical Mi A2/API 29 and API 35 ATD, 1/1 each, with no failures/errors/skips. Both disposable app/test packages were absent after the run.
- Evidence folder: `evidence/t168-permission-log-b8859f87-20261202/` with full build transcript, two JUnit XML reports, source/APK hashes, README and four-entry SHA256SUMS manifest.
- The test emits a synthetic permission-name marker and checks that only the fixed warning, not the marker, appears between bounded markers in the test process's Logcat output. No clipboard, real permission values, credentials or user content are read.
- Reviewer packet revision 4: `evidence/t168-review-followups-b8859f87-20261202/independent-review-followups-v4.md`, SHA-256 `134eefded9ed7afb78e83e292c604d054871371f141fc79c2757113c8d0fe63a`. It requests dispositions on twelve unique rows, including `U-APP-STARTUP-PERMISSION-LOG-001` and `U-APP-STARTUP-PERMISSION-LOG-INSTRUMENTED-TEST-001`. Original response CSV and overall Pending disposition are unchanged; T168 stays open.
- Review the v4 packet and `SHA256SUMS.txt`; record a dated reviewer addendum with row-specific dispositions. Do not change the reviewer response template or infer overall readiness.

## T168 API 35 macrobenchmark trace diagnosis — 2026-12-02

- Repeated the frozen candidate benchmark on API 35 AOSP ATD from short checkout `C:\t168`, fixing the earlier output-path length problem. The test still failed at FrameTimingMetric extraction. A parseable trace was retained; Trace Processor confirmed 215 actual / 140 expected system rows and no actual or expected frame rows for `com.chimali.benchmark`.
- Ran the same test on a standard API 35 Google APIs emulator. AndroidX rejects emulator benchmarking by default; with `androidx.benchmark.suppressErrors=EMULATOR`, the synthetic five-iteration test passed and target frame rows appeared. The metrics are diagnostic only and invalid for performance claims.
- Evidence folders: `evidence/t168-macrobenchmark-api35-atd-b8859f87-20261202/` and `evidence/t168-macrobenchmark-api35-googleapis-b8859f87-20261202/`. Both preserve raw traces, transcripts/reports, hashes and manifests. The analysis file records queries and conclusions.
- Follow-up packet revision 5: `evidence/t168-review-followups-b8859f87-20261202/independent-review-followups-v5.md`, SHA-256 `83563340208570ad3acb9b867ee2a6788c1edec793b94fb0286676239515f32f`. It requests reassessment of `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` and asks the reviewer to verify a possible prior target-versus-harness APK digest mismatch. Revision 4 remains preserved.
- Original reviewer CSV/Pending disposition remain unchanged; effective tally remains 9 accepted with limitations / 338 unresolved pending new reviewer response; T168 remains unchecked. No emulator performance claim is made.

## T168 exact-candidate manifest merge follow-up — 2026-12-02

- From detached clean checkout `C:\t168-manifest`, verified frozen candidate commit/tree `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea` and ran `:app:processReleaseManifest`, `:app:processReleaseResources`, and `:app:processDebugManifest`; all succeeded.
- Release merged manifest has `allowBackup=false`, `fullBackupContent=@xml/backup_rules`, and `dataExtractionRules=@xml/data_extraction_rules`. Packaged rules exclude root/file/database/sharedpref/external and device-protected counterparts; data-extraction rules cover cloud backup and device transfer. CAMERA is absent from release merge and present in debug merge.
- Evidence: `evidence/t168-release-manifest-b8859f87-20261202/` with merged manifests, packaged XML, transcripts, README and checksums. This is static variant-merge evidence only; it proves no device/OEM backup behavior, runtime grants, production signing, or production R8.
- Reviewer follow-up v6: `evidence/t168-review-followups-b8859f87-20261202/independent-review-followups-v6.md`; asks reassessment of three manifest rows while preserving prior request/review artifacts. Response CSV and overall Pending disposition were not changed.
- Candidate remains frozen and T168 remains unchecked. No files were staged or committed. Temporary worktree `C:\t168-manifest` was removed after stopping its idle Gradle daemon; the folder and Git worktree registration are gone.


### T168 exact-candidate APK manifest inspection — 2026-12-02

- Built `:app:assembleRelease` in a clean detached checkout of `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`; Gradle reported `BUILD SUCCESSFUL` (389 tasks).
- APK SHA-256 `30d33b850a37f9db49516a9cd3d864bea22aeffac9eb0f1673c8ee2af29250b4`, size 62,875,984 bytes. `apkanalyzer` output shows package `com.chimali`, `allowBackup=false`, no CAMERA permission, and both backup rules. Shrinker renamed XML resource files to `res/Qq.xml` and `res/4j.xml`; decoded outputs preserve all exclusions for cloud backup and device transfer.
- `apksigner verify` passed using v2; certificate is Android Debug (SHA-256 `f6c948b953eb7ec7153e95f0ae4830254c7b0f882cb741e54a18e21a2a3c7510`). APK is R8/resource-shrunk release variant but not production-signed. The APK binary is not retained; build transcript, fingerprint, signer report and decoded package artifacts are retained in `evidence/t168-release-manifest-b8859f87-20261202/`.
- Reviewer handoff v7 supplements manifest follow-up 10 with the package-level outputs and requests three manifest-row reassessments. Device backup/restore/transfer, OEM behavior, runtime permissions, production signing, and overall readiness remain unresolved. Original response CSV/disposition remain unchanged.
- The Gradle daemon was stopped and Git removed the worktree registration, but Git then failed to delete `C:\t168-apk` (`Invalid argument`). The unregistered checkout directory was later restored from the frozen candidate archive and Gradle clean removed its generated outputs. It now contains the source checkout only (660,276,060 bytes, about 630 MiB). Direct recursive deletion was rejected by automatic policy; it remains at that exact path for manual cleanup.


### T168 HMAC-secret processor Android evidence — 2026-12-02

- Exact candidate source came from b8859f87 / tree 21a4afea. A temporary app androidTest overlay ran three synthetic HmacSecretProcessor cases on the unminified isolated heapAudit target; all passed 3/3 on physical Mi A2/API 29 and API 35 ATD. No real credential, wallet or host was used.
- The same overlay failed 3/3 on shrunkDebug with NoSuchMethodError; R8 usage lists HmacSecretProcessor.process as removed. This is a test-overlay limitation for a method not reachable from the minified target. Candidate GetInfo does not advertise hmac-secret and AssertionExtensionOutputProvider returns null.
- Evidence: evidence/t168-hmac-device-b8859f87-20261202/; packet v8: evidence/t168-review-followups-b8859f87-20261202/independent-review-followups-v8.md. Both checksum manifests must be verified before review.
- Runtime test only establishes Android JCA execution and selected buffer ownership with a fake provider. JCA provider copies, full heap/provider/native erasure, production signing/R8, and live CTAP2 remain unresolved. Reviewer CSV/disposition unchanged; T168 remains open.
- C:\t168-apk remains an unregistered task-created checkout. The instrumentation test overlay file was removed, and Gradle clean deleted the generated APKs, mappings, and build outputs. The remaining C:\t168-apk folder is an unregistered source checkout of the frozen candidate (660,276,060 bytes, about 630 MiB); automatic policy rejected recursive deletion, so manual cleanup is still needed. It was restored from the frozen Git archive after Git worktree removal partially deleted it.



### T168 manifest review correction — 2026-12-02

- Prepared reviewer packet `evidence/t168-manifest-review-correction-b8859f87-20261202/independent-review-handoff.md` with a one-file SHA256SUMS manifest. It requests a scoped reassessment of `U-APP-DEBUG-CAMERA-MANIFEST-001`, `U-APP-MANIFEST-BACKUP-001`, and `U-APP-MANIFEST-PERMISSIONS-001` against the already retained b8859f87 merged manifests and APK-decoded resources. All 15 supporting evidence-manifest entries verify. Candidate commit/tree remain `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- The reviewer’s v9 rationale says merged/package evidence is absent, but these artifacts establish that narrow static configuration. The packet asks for corrected factual rationale and separate row dispositions; runtime permission flows, actual backup/transfer behavior, OEM behavior, and production signing/R8 remain open. Original 347-row CSV and Pending overall disposition are unchanged; T168 remains unchecked.
- Recent D: cleanup checks: `D:\temp\chimali-t123-5148-current` is a clean registered worktree (~1.81 GB) with branch `codex/t123-coverage-5148` preserved; safe to remove via Git worktree management if no longer needed. `D:\temp\chimali-sec065-remediation-ebbfcd` is a registered worktree (~3.38 GB) with 52 modified/untracked paths; do not remove before preserving those changes. Neither had a matching active Java/Gradle/Studio process at inspection.