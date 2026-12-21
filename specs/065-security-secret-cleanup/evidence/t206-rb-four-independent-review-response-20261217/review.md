# Chimali Feature 065 | Four independent decisions

R. B. / Independent security reviewer | 2026-12-17

For each of the four scopes separately, I did not author or participate in this implementation, remediation, test, original T188 assessment, packet addendum or any prior review of this scope. I rely on session history and owner confirmation for cross-session independence, without a separate audit of other sessions. Eligible for formal independent credit subject to implementation-agent verification. My only earlier review here concerned T242, a different finding. I evaluated the sources and retained records directly. No new runtime tests were performed.

## Verification

Read t181-t188-t241-eligible-reviewer-followup-20261217.md and each original instruction set and template under specs/065-security-secret-cleanup/evidence. Verified supplemental ZIP 8b087c3a70c1f4fd316b25b2d2bb358fa27c751f414acedfab292d86fb6c454e, CRC and payloads. Its enclosed manifest hashes to 6af8cfd6f20398cd0ea61f4f34b15ff4e3badbed22e654944ba65df216c8374f. The follow-up omitted the final f. No supplemental decision was imported.

The isolated batch passed CRC, SHA-256 3f9d76f5c812a91a1afae19c7790fd9026e0a5b178c9cc0c50e487bdbfcfde15 and five manifest entries, manifest afaada12fdeee0eaa041e67949671e48c453731f69cc2b4288c36440ed7c8c39. verify_batch.py and all candidate verifiers exited zero. Independently checked child CRCs, manifests, matching archive bytes and unpacked members. The schema ZIP used by verify.py resides inside its packet directory. Prompt execution files match across packets and represent one shared run.

## 1. T241 | Complete with limitations

c3116e95f388b7ce0d68b2e5bf601cec8b851841 / 9b1c1572dc87918a393752a127b42145f4f147df

t241-registration-prompt-callback-independent-review-c3116e95-20261217.zip | bd07585e9670ad3954ff2c27283204dc8f6f098bf5af66992c189c2742b90672 | 18 entries, five Git-bound sources, verify_packet.py passed.

Prompt 11 was cancelled once. After launch 12, delayed success produced one verified Success(11) and left the last session at zero cancellations. Disposal raised that count to one, showing ownership survived. Source pairs the session with the launch ID and clears only on a match. The mock does not forbid an additional Success(12) or assert exactly two launches. The source dispatches once and the counter transition distinguishes the replacement. Fake sessions do not establish real dialog timing, synchronous callbacks, authentication or heap cleanup. This meets the delayed-callback criterion. No additional evidence required for that task boundary. No row-level disposition for A6.

Compared the inline code removed in 28333ff9 with the candidate launcher and screen. Production defaults to Android, resolves FragmentActivity through wrappers and routes missing activity to failure with the launch ID. PromptInfo keeps effect title/subtitle and allowFidoUserVerification. Candidate UserVerificationPromptInfo.kt uses strong biometric OR device credential on API 30+ and setDeviceCredentialAllowed(true) below. The main executor adapter forwards success or error code and string. Session cancellation delegates to cancelAuthentication. Matching cancel effects cancel and clear, mismatches do nothing. Disposal cancels and clears the remaining session.

One ordering change matters for scope. The old code stored ownership before authenticate. Now launch calls authenticate before returning the handle for storage. An inline terminal callback could precede storage and leave a completed handle recorded. The retained delayed test cannot establish reentrant behavior. No such execution is evidenced. For a stronger timing claim test completion inside launch and verify disposal does not cancel a completed handle.

build-provenance.json and execution/attempt-1-device-lost.log and attempt-2-device-lost.log show missing emulator-5556 during retrieval despite successful Gradle summaries. Neither earns test credit. attempt-3-success.log, exit code 0, TEST-Android-ATD-API35.xml and test-logcat.txt support exactly one delayedCallbackFromCancelledPromptKeepsReplacementPromptOwnedAndCarriesOldId case, 1.932 s, no failures, errors or skips on API 35 x86_64 at 127.0.0.1:5557. Three untracked sibling tests were disclosed. No clean build, independent APK reproduction, new host integration run, physical device or real ceremony claimed.

## 2. T188 | USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001 | Accepted with limitations

c3116e95f388b7ce0d68b2e5bf601cec8b851841 / 9b1c1572dc87918a393752a127b42145f4f147df

t188-registration-prompt-screen-review-c3116e95-20261217.zip | 5f388390c4380aad995aaaf0635e2af9e3d3f73ef2aa5568f98c16ff0de16aa6 | 17 entries, four Git-bound sources, verify_packet.py passed.

RegistrationPromptScreen.kt lines 87–149 and the shared API 35 case support a distinct UI ownership decision. Prompt 11 was cancelled once. After launch 12, delayed success produced one verified Success(11) and left the last session at zero cancellations. Disposal raised that count to one, showing ownership survived. Source pairs the session with the launch ID and clears only on a match. The old callback is forwarded with its own ID rather than suppressed at the screen. ERROR_CANCELED and ERROR_USER_CANCELED map to “Verification cancelled by user” even for system cancellation. Other errors forward the supplied text unchanged. Both paths retain the originating ID. Only a matching ID clears ownership. The real ViewModel checks the ID before accepting a result. RegistrationPromptViewModel.kt guards consumption before setting error state and emitting a snackbar. Forwarding text is not sanitization. The mocked ViewModel does not exercise that guard. The mock does not forbid an additional Success(12) or assert exactly two launches. The source dispatches once and the counter transition distinguishes the replacement. Fake sessions do not establish real dialog timing, synchronous callbacks, authentication or heap cleanup.

Direct error handling remains unverified at runtime. This limits coverage without blocking the exercised ownership claim because source shows the same identity check on both terminal paths and the test observes disposal after stale success. No blocking follow-up. To extend coverage inject both cancellation codes and one other error for stale and current IDs. Assert exact failure ID/text, no extra intent, stale replacement cancelled once on disposal and completed current session not cancelled again.

## 3. T188 | USAGE-U-FIDO-PAIRED-HOST-SCHEMA-001 | Accepted with limitations

440009e7017e68c83875e20f07355ad34b4d4b1b / a24825adf4232d35f269575484993177be9f0d91 | parent 5e507937a283201fee633315f16d2c404b560532

t188-paired-host-schema-followup-20261217.zip | b8f193af8482281ab12147a5a06a968e34bc1da66907675ad6942c86b28399ef | 14 entries. verify.py passed. Only PairedDeviceSchemaCleanupTest.kt changed, blob 08f9d8cc2416169e5f14735bfe62f4b44a88a7aa.

Candidate PairedDevice.sq declares mac_address as primary key and restricts DELETE and lookup by equality. PairedDeviceRepositoryImpl.kt passes the address through and maps select_all fields into the Flow. The fresh in-memory JDBC database held two rows with distinct primary keys. Deletion returned Outcome.Success, the targeted lookup was null, and the sole survivor matched address, name, alias, class and both timestamps. Flow.first() equalled the complete expected singleton. Addresses end in 01 and 02. Initial count plus keyed saves support distinct insertion without separate pre-delete readbacks. Equal created/last-used values cannot detect swapped timestamps. The class is shared. A first emission does not prove live invalidation.

source-binding.json matches retained TEST-com.chimali.fido2.data.database.PairedDeviceSchemaCleanupTest.xml SHA-256 0fb8cb2391d3599f90b405c27fd49ad2cb6dfe73eac8c19865518658d9c1c565, 1/1 with zero failures, errors or skips. focused-gradle-run-exact-commit.txt reports 56 executed and exit 0. result.txt says 03:06:19.800Z while XML says 03:09:22.444Z on December 17. Both postdate the 03:03:03Z commit. Logs do not uniquely correlate those timestamps. Count only the hashed XML. Unrelated checkout changes and inconsistent summary timestamp. No Android, migration, WAL, page, durable-media or physical erasure claim. Exact test source and convergent checks suffice for logical deletion. No further evidence needed unless asserting unique run provenance, which needs a run-linked report and log. No heap/native/provider evidence or T207 transfer.

## 4. T181 | U-FIDO-PERF-OVERHEAD-CONTROL-DEVICE-TEST-001 | Accepted with limitations

217156ca121b3e4453176502ba7ab36fdfa233d7 / f2d27c92e637c0dc9a54c7c5af27572bf7f6f5d2

t181-device-test-harness-assumption-217156c-20261216 | original manifest bd06735046d720796e33393dfd047af65aabc7304f387f40002517a40c67cb90 verified 14/14 and unchanged on recheck. verify_packet.py passed. Retained APK verified in place, 163254476 bytes, SHA-256 6deec7dc582014ff0e3f0691ad8a502050bf12af59762ccd64c9bdf5659c1f1c.

LowerOverheadControlExplorationDeviceTest.kt replaces check with assumeTrue for SDK >= Q && Trace.isEnabled() before argument validation. These are environmental prerequisites. The diff leaves subsequent workload checks intact. prior-c90-device-report.xml shows IllegalStateException for this test. device-info.txt records emulator-5554 API 35 x86_64 and debug.atrace.tags.enableflags=0. With the SDK condition met, the failed assumption identifies disabled tracing. instrumentation-raw.txt records one start, numtests=1 and one -4. instrumentation.txt reports OK (1 test), a runner summary. On API 35 with tracing disabled, collectMatchedControls raised AssumptionViolatedException with one terminal status -4 before measurement. The unchanged API and tracing predicate now gates the workload with assumeTrue. No further run needed for this skip claim.

excluded-gradle-connected-zero-tests.xml contains zero tests. candidate-and-run.txt discloses unrelated untracked device tests and compile-output.txt shows compile UP-TO-DATE. The digest identifies retained bytes without independently attesting a clean build or installed binary. No tracing-enabled measurement, API 29, clean build, heap or workload pass. Exclude zero-test Gradle XML. See review.md for provenance and source erratum. Stronger claims require a clean build with installed APK linkage, a tracing-enabled run with valid arguments and measurements, or a separate API 29 execution respectively.

The original source-bindings.csv repeats blob 5c60dc35a62edc4db22c30ad94e1051ddce0f40a as SHA-256. The separate erratum correctly binds file SHA-256 d96fa3d2ada100c060c364fbba86eb3de6a210bec269dbb070927b67c596fdca. Its five entries passed, manifest 511b4419715e5ca557d0203717d8823505098642acb1627db0059637f979d696. verify_erratum.py checks lengths, blob identity and source bytes. Both test_verify_erratum tests passed including rejection of blob substitution. This resolves the metadata issue for this review only.

## Reconciliation

Verify eligibility and response hashes before reconciling each exact scope once. No blocking remediation identified. Preserve A6, T242, supplemental, f5 and c90 history. No ledger edits, tally changes, broader task or register closure, T207 or T189 decision, target publication, production, signing/R8, release, hosted integration or promotion authorization.
