# T168 independent security review — candidate 237200a

## Purpose and disposition requested

This packet requests independent review of candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` (tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`). It is not integration or release approval. The response template has 348 rows with all reviewer-owned fields blank. Review this exact candidate from scratch; **no earlier candidate dispositions transfer**.

## Candidate changes under review

Compared with d16, the product change is `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/coordinator/PairedDeviceEventCoordinator.kt`: event collection now subscribes synchronously before construction returns, and the coordinator implements `AutoCloseable` to cancel its owned collector. A new host test publishes a synthetic `InteractionSuccessful` event through the production event bus/use case and checks saved host identity; a second test verifies blank addresses produce no repository write. Since a86, `PayloadCopyOwnershipTest` also gained four idempotent `clearMemory()` tests that assert original constructor-owned arrays are zeroed for custom fields, passwords, secure notes, and credit cards. The exact 6/6 passing report is `candidate-run/reports/tests/feature/vault/build/test-results/testDebugUnitTest/TEST-com.chimali.feature.vault.internal.payload.PayloadCopyOwnershipTest.xml` (SHA-256 `988ddbaf2f2618496af1772108fb84614b7a833950db1fdb52253c21e9cf9cc7`). Exact source blobs and hashes are in `candidate-delta/`. The previously moved credential-list benchmark is represented at its current `macrobenchmark/` path in the source inventory; it is not missing.

The prior d16 release-signing change remains in this candidate. Production release signing/R8 remains unverified because no production signing key or artifact was available. The host event tests do not establish live Bluetooth or encrypted database behavior. The payload clearing tests prove only the tested JVM `CharArray` owners are filled with zero by these methods; they do not prove all heap copies, platform/provider buffers, native storage, or physical erasure.

## Exact capture and comparison

- Candidate/run: `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / `8910af3d-9b5a-425b-8361-8f276f6748b6`; tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`.
- Harness: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`.
- API 35 AOSP ATD capture: 306 suites / 1953 cases; 1948 passed, 5 optional skips, 0 failures/errors. Repository instruction coverage: 68.38%.
- `:core:bluetooth` is `RemovedFromCandidate`; its proof binds the original target, published transformed-target inventory/counters, and this candidate commit/tree.
- Canonical comparison against the owner-reviewed transformed target passed floors, compatibility, and regression. Decision type is `TransformedTargetComparisonOnly`; promotion is ineligible, publication is Pending, integration is Unverified.
- Protected original target: `f1fd56baf8641cea99edc7fafa8725fdda21044c` / tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`. Tested transformed target: `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6` / tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`, accepted run `5826020c-430c-4dc2-82cd-3bee8014a5ae`.
- Capture retained a post-workload cleanup warning: `run-as: unknown package: com.chimali.fido2.test`. It remains Unverified.

## Historical evidence and remaining limits

The `runtime-supplements/local-profile-lifecycle-api29-api35-237200a-20261207/` folder contains exact-candidate API 29/API 35 device evidence for `U-FIDO-LOCAL-PROFILE-DB-TEST-001`; its manifest binds both reports to this packet capture and candidate source inventory. The `runtime-supplements/heap-mnemonic-owner-237200a-20261207/` folder contains exact-candidate synthetic mnemonic/provider heap evidence on API 29 and API 35; no target markers are strongly rooted after disposal, but API 29 has unrooted terminal mnemonic/PRK matches of unknown origin. Raw HPROFs and marker dictionaries remain restricted outside the packet. The `runtime-supplements/diagnosticrelease-vault-wiring-237200a-20261207/` folder contains exact-candidate API 29/API 35 `diagnosticRelease` runtime evidence for the narrow diagnostic vault R8 seam and clipboard DI binding/module-order rows; it does not establish production R8/signing or clipboard lifecycle cleanup. The `runtime-supplements/heap-vaultviewmodel-delete-237200a-20261207/` folder contains exact-candidate synthetic vault list/deletion heap evidence on API 29 and API 35 for `U-VAULT-ITEM-MUTABLE-OWNER-001`, `U-VAULT-LIST-STATE-OWNER-001`, and `U-VAULT-REPOSITORY-READ-OWNER-001`. Three target markers are strongly rooted while active and none after deletion/terminal on both devices; unrooted terminal matches remain with unknown origin. This does not establish byte zeroization, every heap copy, database/WAL/native/provider/physical-media erasure, production R8, or broad device behavior. Other d16 runtime supplements, navigation aids, and prior responses remain historical context only. Do not transfer any prior disposition. See `prior-review/d16-independent-review-response/` for the prior disposition (174 Accepted with limitations / 174 Unresolved; overall Pending).

Known limits include automatic clipboard cleanup after ordinary process termination and force-stop (the former is Observed not to occur in the tested cohort; the latter remains Unverified), production signing/R8, live HID/BLE ceremony, OEM and iOS breadth, storage/provider/native/physical-media erasure, hosted integration, and multiple owner rows without candidate-bound runtime/heap evidence. The five optional skips are in the non-required LeakCanary mnemonic heap-audit suite.

## Exact-candidate clipboard interruption evidence

`runtime-supplements/clipboard-interruption-api29-api35-237200a-20261207/` contains six current-candidate runs on the physical Mi A2/API 29 and AOSP ATD/API 35. The scheduled-attempt runs observed the scheduled clear request and absence while the target remained alive. Ordinary `am kill` after backgrounding left the marker present beyond 30 seconds on both devices with no target terminal outcome (`Observed`). Force-stop left it present beyond 30 seconds on both devices with no target outcome (`Unverified`). The independent observer then used ownership-checked cleanup and verified absence; this is not automatic target cleanup. The evidence maps to `U-CLIP-OBS-HOST-CTRL-027`, `U-CLIP-OBSERVER-ACTIVITY-001`, `U-CLIP-OBSERVER-ISOLATION-TEST-001`, and `U-CLIP-TARGET-AUDIT-ACTIVITY-001`. One failed API 29 preflight attempt is retained but excluded because the isolated packages had already been uninstalled before the run; no copy or observation occurred. Run `python runtime-supplements/clipboard-interruption-api29-api35-237200a-20261207/verify-clipboard-interruption.py`.

## Required reviewer return

1. Verify packet hashes and run `python verify-packet.py`. Confirm candidate commit/tree, run, harness, target and removal proof.
2. Review all 348 rows independently and complete the five reviewer fields. Do not transfer any prior disposition.
3. Reassess `U-FIDO-PAIRED-HOST-SAVE-001` against its exact candidate host report and state the narrow support and remaining runtime/storage limits.
4. Disposition prior concerns (clipboard assertions and termination, exceptional cleanup, Bluetooth exception handling, report attribution, inventory descriptions, FIDO hmac/signing, and vault deletion) as resolved, open, unsupported or out of scope with evidence.
5. Record reviewer identity/independence, row tally, rationale, accepted limits and overall disposition. Keep Pending if evidence is insufficient.
6. Return a sibling folder with completed CSV, disposition, findings and final checksums; leave this packet and blank template unchanged.



## Exact-candidate passkey identity disposal heap evidence

runtime-supplements/heap-passkey-owner-237200a-20261207/ adds the exact-candidate credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners cohort on API 29 Mi A2 and API 35 AOSP ATD. It is linked to U-APP-MNEMONIC-LEAK-TEST-001 as a separate passkey identity checkpoint. The test passed 1/1 on each device. Active roots trace through the Activity ViewModelStore and CredentialManagementViewModel.fullCredentialList into PasskeyCredential; after disposal no target marker is strongly rooted. Terminal unrooted matches remain (API 29 [3,3,6,16,6]; API 35 [3,3,6,14,6]) and their origin is unknown. The test asserts zeroing of the specific synthetic sensitive text owners and credential-ID bytes. This does not establish all-copy erasure, heap-wide zeroization, native/provider/keystore or database/WAL/physical-media erasure, production R8/signing, or OEM breadth. Raw HPROFs and marker dictionaries remain in the restricted local folder recorded in the manifest; only sanitized counts and hash bindings are in this transferable packet. Run python runtime-supplements/heap-passkey-owner-237200a-20261207/verify-passkey-heap.py to validate.

## Clipboard error source/report crosswalk

The author-generated `reviewer-navigation/clipboard-error/` crosswalk links `U-CLIP-ERROR-001` to `ClipboardErrorTest.clipboardErrorsDiscardCallerAndPlatformDetails()` in the exact candidate capture (1 test, 0 failures/errors/skips). It also binds the test source hash and production `ClipboardError.kt` hash to candidate `237200aa`. This is host-only evidence of fixed messages, discarded causes, and sanitized `toString`; it does not establish Android/iOS clipboard lifecycle behavior. Reviewer disposition remains blank.

## Exact-candidate BouncyCastle diagnosticRelease evidence

`runtime-supplements/bouncycastle-provider-diagnosticrelease-api35-237200a-20261207/` contains the exact-candidate API 35 minified `diagnosticRelease` provider test and build receipts for `U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001`. It verifies target-APK classloader presence and three synthetic algorithm cases; it does not call `BouncyCastleLoader.ensureRegistered`. The variant uses development signing and extra diagnostic R8 rules, so do not treat it as production R8/signing evidence. Run its verifier and preserve this narrow scope.

## Exact-candidate app-shell overlay evidence

`runtime-supplements/app-shell-overlay-api29-api35-237200a-20261207/` maps `AppShellWithOverlayTest` to the app-shell owner rows. Both UI tests passed on Mi A2/API 29 and AOSP ATD/API 35. The assertions are limited to Compose retention and restoration of the pending consent prompt; they do not prove secret or ViewModel heap cleanup. The test ran under debuggable `shrunkDebug`, so production R8/signing remains unverified. Run the supplement verifier before relying on the result.

## Exact-candidate app process-restart evidence

`runtime-supplements/app-process-restart-api29-api35-237200a-20261207/` contains runner copies, console transcripts, and a verifier for `U-APP-PROCESS-RESTART-TEST-001`. The synthetic registration and fresh-process recovery/assertion phases each passed on Mi A2/API 29 and AOSP ATD/API 35. This is supplemental evidence outside the canonical coverage run; it does not change `matching_suite_count`. It uses `shrunkDebug`, whose debuggable state disables R8 optimization/obfuscation, and it is not production signing/R8 or live HID evidence. Run the supplement verifier before relying on it.

## Exact-candidate FIDO HMAC / CTAP boundary crosswalk

`reviewer-navigation/hmac-secret-boundary-237200a-20261207/` maps the candidate source tree and exact-capture JUnit reports for local PRF derivation, CTAP extension omission, GetInfo non-advertisement, assertion signing without extension output, and response framing. Run its verifier as a hash/counter/source-binding check. This is navigation evidence only: `CredentialBoundHmacDeriver` is not the removed CTAP `HmacSecretProcessor`; CTAP `hmac-secret` remains unsupported and fail-closed. The host reports do not establish protocol interoperability, live HID behavior, production signing/R8, provider-copy erasure, or heap-wide zeroization. The reviewer must independently disposition the historical HMAC/signing concern; the reviewer CSV remains unchanged.

## Exact-candidate reviewer navigation aids

The current-candidate aids are in `reviewer-navigation/report-name-candidates-237200a-20261207/` and `reviewer-navigation/source-reference-candidates-237200a-20261207/`. They bind 54 filename leads and 48 source-reference leads to candidate 237200aa and capture 8910af3d. The remaining 165 rows with no unique report/source lead are in the generated manual review queue. These are navigation aids only: they make no coverage claim or disposition, and the reviewer must inspect each assertion and preserve Unresolved where evidence does not support it. Legacy d16 navigation aids remain historical.

## Exact-candidate ambiguous source-reference leads

`reviewer-navigation/ambiguous-source-reference-candidates-237200a-20261207/` expands the 57 ambiguous rows in the current 237200aa manual queue into 494 candidate source/test/report pairs across 160 captured suites. Each pair is bound to current candidate sources and report hashes. These multiple matches are navigation only; they do not establish assertion relevance or security coverage. Reviewer dispositions remain blank.
