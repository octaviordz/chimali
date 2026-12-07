# T168 Independent Review Follow-ups — Candidate `b8859f87`

Date: 2026-12-02

## Candidate and review state

- Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Original response CSV: `evidence/t168-independent-review-response-b8859f87-20261201/t168-independent-review-response-completed.csv`, SHA-256 `700d71ef53b957b499b388d67999b0b74f77ca37e6666d21faea6cda64d90886`.
- Original overall disposition: Pending, SHA-256 `14f1990e2a11bba3833c3ce4b11369c3f49cf2eec4e747f30254b2c5e210ef3a`.
- Effective tally through prior accepted addenda: 9 accepted with limitations / 338 unresolved. These follow-ups have not changed the tally or original reviewer artifacts.

## Follow-up 1 — clipboard cleanup under process lifecycle

Review `evidence/t168-clipboard-force-stop-b8859f87-20261202/independent-review-handoff.md` and its four-entry `SHA256SUMS.txt`. Paired physical Mi A2/API 29 observations show a clear request submitted 37 ms after the 30-second deadline while the target remained runnable, then an observer-confirmed absent clip. After force-stop, no target terminal outcome was available and the synthetic marker remained after the deadline; an external observer later cleared it after an ownership check.

Please disposition `U-CLIP-TARGET-AUDIT-ACTIVITY-001` and `U-CLIP-OBS-HOST-CTRL-027`. Keep force-stop cleanup Unverified unless evidence supports a narrower conclusion. Do not attribute the observer's clear to the target.

## Follow-up 2 — replacement and ownership-unavailable behavior

Review `evidence/t168-clipboard-replacement-b8859f87-20261202/independent-review-handoff.md` and its six-entry `SHA256SUMS.txt`. On the Mi A2/API 29, the observer replaced the synthetic clip before the scheduled callback. The target returned `SkippedOwnershipUnavailable` without a clear attempt; the observer still saw the replacement afterward. Two corrected runs report a limited pass; the first harness false failure is preserved. The updated classifier accepts an ownership-unavailable outcome only when independent observation says `replaced`; marker-match remains a failure. A separate observer ownership-check receipt verifies the synthetic replacement cleanup.

Reassess the same two clipboard target/controller rows. The target did not prove it read and identified the replacement, and the later observer cleanup is not target cleanup.

## Follow-up 3 — clipboard DI row

Review `evidence/t168-clipboard-di-resolution-b8859f87-20261202/independent-review-handoff.md` and its two-entry manifest. Exact-candidate `VaultPasskeyWiringTest#productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder` resolves `ClipboardManagerService` from the production graph and both isolated module orders in the passing API 35 report. This corrects the rationale for `U-APP-CLIPBOARD-DI-001`, which said the test only checks that Koin exists. Assess DI resolution only; lifecycle cleanup, heap, and production signing/R8 remain outside the test.

## Follow-up 4 — Application trim callback

Review `evidence/t168-app-session-trim-b8859f87-20261202/independent-review-handoff.md` and its two-entry manifest. The exact-candidate API 35 `WalletSessionMemoryPressureCallbackTest` resolves the production Application/provider graph, directly invokes three severe trim levels, and verifies session-generation fencing. This corrects the claim that no b8859 runtime evidence exists for `U-APP-SESSION-TRIM-001`. It does not induce actual memory pressure or prove OS delivery, borrower cancellation, or complete cleanup.

## Follow-up 5 — other mapped API 35 instrumentation

Review `evidence/t168-runtime-attribution-b8859f87-20261202/independent-review-handoff.md` and its two-entry manifest for:

- `U-APP-SHELL-OVERLAY-001` and `U-APP-SHELL-OVERLAY-TEST-001`: two API 35 ATD app-shell tests passed using synthetic UI/navigation state; no real secret owner or cleanup is exercised.
- `U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST`: one API 35 ATD paired-device lifecycle test passed using a synthetic device; this is not live Bluetooth HID or a real host disconnect.
- `U-WALLET-TRIM-CALLBACK-TEST-001`: same directly invoked trim callback test as Follow-up 4; no real OS pressure was induced.

These reports correct claims that the exact-candidate tests did not run. Their narrow assertions do not prove broader secret cleanup or platform behavior.

## Follow-up 6 — MainActivity foreground-owner lifecycle test overlay

Review `evidence/t168-mainactivity-onstop-b8859f87-20261202/README.md` and its four-entry `SHA256SUMS.txt`. The production `MainActivity.kt` source SHA-256 matches candidate `b8859f87`; the added test source was not part of that frozen commit. It launches the production MainActivity, moves it to `CREATED` to deliver `onStop`, and asserts that a synthetic suspended `FOREGROUND` owner is cancelled while an `AUTHENTICATOR` owner remains active. The focused `shrunkDebug` instrumentation passed 1/1 on physical Mi A2/API 29 and 1/1 on API 35 ATD.

This is an implementation-authored test overlay built against candidate production code, not a test contained in candidate `b8859f87`. Please assess whether the exact source/APK/test/report identities support a supplemental limited disposition for `U-APP-FOREGROUND-SESSION-001`; if candidate-contained tests are required, retain the row as unresolved until a refreshed candidate includes this regression. The test does not provision a wallet or prove borrower cleanup, buffer zeroization, heap/provider erasure, or production R8 behavior.

## Follow-up 7 — production-app process restart

Review `evidence/t168-process-restart-b8859f87-20261202/README.md`, its four-entry `SHA256SUMS.txt`, and both device transcripts. The exact candidate's existing `ProductionAppProcessRestartTest` and runner were executed on physical Mi A2/API 29 and API 35 ATD. On each device, synthetic P-256 registration passed, the target package was force-stopped and confirmed absent, and a fresh process recovered the credential and passed assertion signing/verification. The candidate target/test APK, test source, runner source, transcripts, and package cleanup are hash-bound in the handoff.

This addresses candidate runtime execution for `U-APP-PROCESS-RESTART-TEST-001`; please assess the test assertion and its narrow supported scope. `shrunkDebug` is debuggable with optimization/obfuscation disabled and development signing; this does not establish production R8/signing, live HID/CTAP2, other OEM behavior, complete erasure, or cleanup if the test runner itself is forcibly interrupted.

## Reviewer response requested

Provide one dated candidate-specific addendum with reviewer identity/role, candidate commit/tree, hashes reviewed, and separate row dispositions/rationales for these ten unique rows: `U-CLIP-TARGET-AUDIT-ACTIVITY-001`, `U-CLIP-OBS-HOST-CTRL-027`, `U-APP-CLIPBOARD-DI-001`, `U-APP-SESSION-TRIM-001`, `U-APP-SHELL-OVERLAY-001`, `U-APP-SHELL-OVERLAY-TEST-001`, `U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST`, `U-WALLET-TRIM-CALLBACK-TEST-001`, `U-APP-FOREGROUND-SESSION-001`, and `U-APP-PROCESS-RESTART-TEST-001`. For the foreground-session row, state explicitly whether the added lifecycle test overlay is adequate for a supplemental limited disposition or whether the test must first be included in a refreshed candidate. For the process-restart row, state the supported scope and remaining limitations. Preserve the original response CSV and Pending disposition. Do not infer integration or release readiness. T168 remains open.

## Follow-up 8 — startup permission warning Logcat test

Review `evidence/t168-permission-log-b8859f87-20261202/README.md` and its four-entry `SHA256SUMS.txt`. The exact frozen candidate's existing `MainActivityPermissionDiagnosticInstrumentedTest` passed on physical Mi A2/API 29 and API 35 ATD (1/1 each, zero failures/errors/skips). The synthetic test verifies the fixed denied-permission warning reaches the app process's bounded Logcat segment while a synthetic permission-name marker does not. It does not inspect real permission values or user data.

Please provide candidate-specific dispositions for `U-APP-STARTUP-PERMISSION-LOG-001` and `U-APP-STARTUP-PERMISSION-LOG-INSTRUMENTED-TEST-001`, stating the narrow assertion supported and remaining limits. This evidence does not establish production R8/signing or general logging safety.

## Reviewer response requested

Provide one dated candidate-specific addendum with reviewer identity/role, candidate commit/tree, hashes reviewed, and separate row dispositions/rationales for these twelve unique rows: `U-CLIP-TARGET-AUDIT-ACTIVITY-001`, `U-CLIP-OBS-HOST-CTRL-027`, `U-APP-CLIPBOARD-DI-001`, `U-APP-SESSION-TRIM-001`, `U-APP-SHELL-OVERLAY-001`, `U-APP-SHELL-OVERLAY-TEST-001`, `U-SEC065-FIDO-013-PAIRED-LIFECYCLE-TEST`, `U-WALLET-TRIM-CALLBACK-TEST-001`, `U-APP-FOREGROUND-SESSION-001`, `U-APP-PROCESS-RESTART-TEST-001`, `U-APP-STARTUP-PERMISSION-LOG-001`, and `U-APP-STARTUP-PERMISSION-LOG-INSTRUMENTED-TEST-001`. For the foreground-session row, state explicitly whether the added lifecycle test overlay is adequate for a supplemental limited disposition or whether the test must first be included in a refreshed candidate. For process restart, state the supported scope and remaining limitations. For both permission-log rows, distinguish the tested synthetic warning behavior from broader logging safety. Preserve the original response CSV and Pending disposition. Do not infer integration or release readiness. T168 remains open.

## Follow-up 9 — API 35 macrobenchmark diagnostics and artifact binding

Review the new evidence in `evidence/t168-macrobenchmark-api35-atd-b8859f87-20261202/` and `evidence/t168-macrobenchmark-api35-googleapis-b8859f87-20261202/`, including both manifests, the API 35 ATD trace, the five standard-emulator traces, the full build transcript, and `trace-analysis.md`.

The API 35 AOSP ATD test still fails. The short-path capture confirms a parseable trace with 215 actual and 140 expected system frame rows but 0 actual / 0 expected rows associated with the `com.chimali.benchmark` process. On the standard API 35 Google APIs emulator, the test passes only after `androidx.benchmark.suppressErrors=EMULATOR`; that diagnostic run emits target frame rows but its timing data is explicitly not valid performance evidence. Please reassess `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` and state whether this changes any supported claim. Do not treat the standard-emulator timings as a pass or extrapolate them to a physical device.

Also verify the possible APK-binding discrepancy documented in the diagnostic README: the prior reviewed README's “built app APK” digest `737c15fc...` is the macrobenchmark harness APK digest in this clean rebuild, while the target app APK digest is `379c39b6...`. The prior target APK binary is unavailable, so give an explicit conclusion about whether the historical binding is verified, unsupported, or requires additional evidence. Do not silently rewrite the old reviewed packet.

Preserve the existing 12-row review request, the original response CSV, and the overall Pending disposition. Do not infer integration or release readiness.

## Follow-up 10 — exact-candidate release/debug manifest merge

Review `evidence/t168-release-manifest-b8859f87-20261202/README.md` and verify all nine entries in its `SHA256SUMS.txt`. The release and debug manifest merge tasks were run from the exact detached candidate `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`.

The merged release manifest sets `android:allowBackup=false`, references both backup-rule files, excludes the listed app-data domains from cloud backup and device transfer, and has no CAMERA permission. The merged debug manifest contains CAMERA permission. The evidence is static package-merge output only; it does not establish runtime permission behavior, backup/restore or transfer behavior on devices/OEMs, production signing, or production R8.

Please provide separate candidate-specific dispositions and rationale for `U-APP-MANIFEST-BACKUP-001`, `U-APP-MANIFEST-PERMISSIONS-001`, and `U-APP-DEBUG-CAMERA-MANIFEST-001`. Limit conclusions to what the exact variant merge supports; retain runtime/OEM and production-package behavior as unresolved where not demonstrated.

Preserve the prior twelve-row review request, the original completed response CSV and overall Pending disposition. Do not infer integration or release readiness. T168 remains open.

## Supplement to Follow-up 10 — built APK inspection

The same exact candidate was built using `:app:assembleRelease` from the detached candidate worktree. Review the additional package-bound evidence in `evidence/t168-release-manifest-b8859f87-20261202/`: `release-apk-build.txt`, `release-apk-fingerprint.txt`, `apk-signature-verification.txt`, `apk-manifest.xml`, `apk-backup-rules.xml`, and `apk-data-extraction-rules.xml`, with the evidence directory's updated checksum list.

The generated APK SHA-256 is `30d33b850a37f9db49516a9cd3d864bea22aeffac9eb0f1673c8ee2af29250b4` (62,875,984 bytes). Its packaged manifest has `allowBackup=false`, no CAMERA permission, and references both backup-rule resources. R8/resource shrinking renamed the packaged resource paths; resource-table inspection resolved and decoded both XML resources, confirming exclusions across cloud backup and device transfer. The APK passed v2 signature verification with the Android Debug certificate, so it is not production-signing evidence. The generated APK binary is not retained; the exact candidate build transcript and decoded package outputs are retained for independent reproduction.

Please use this APK-level evidence when dispositioning `U-APP-MANIFEST-BACKUP-001`, `U-APP-MANIFEST-PERMISSIONS-001`, and `U-APP-DEBUG-CAMERA-MANIFEST-001`. Keep actual device backup/restore/transfer, OEM behavior, runtime permission, and production-signing claims unresolved unless other evidence supports them. This is not an overall release-readiness disposition; T168 remains open.

## Follow-up 11 — Android HMAC-secret processor runtime and fail-closed route

Review evidence in evidence/t168-hmac-device-b8859f87-20261202/ and verify its SHA256SUMS.txt.

The temporary implementation-authored test overlay executed on the exact candidate source with a synthetic MasterSeedProvider. On Mi A2/API 29 and API 35 ATD, the isolated heapAudit variant passed all three cases (processor-owned seed copy cleared, borrowed salt preserved, owner-discarded result cleared, unsupported extension omitted). This is a debug-signed, unminified test variant and is not an in-candidate test.

A separate shrunkDebug attempt failed because the R8 output removes HmacSecretProcessor.process; the captured NoSuchMethodError and R8 usage excerpt document that test-only overlay limitation. Candidate source separately shows GetInfo does not advertise hmac-secret and AssertionExtensionOutputProvider returns null for requested extension output.

Please provide a candidate-specific disposition for U-FIDO-HMAC-PROCESSOR-OWNER-001 and state the narrow assertion supported. Keep JCA Mac/SecretKeySpec provider copies, complete heap/provider erasure, live CTAP2 host behavior, and production signing/R8 limits unresolved unless other evidence establishes them.

Preserve the prior fifteen-row review request, the original 347-row response CSV and overall Pending disposition. Do not infer overall integration or release readiness. T168 remains open.

## Reviewer disposition response template

For convenience, a separate 17-row candidate-bound response template is provided at t168-independent-review-disposition-template-v8.csv. It lists each unique row, its original response disposition, and every numbered follow-up section that requests reassessment. The reviewer should fill only the new disposition/rationale/limitations/name/date columns. This template is a handoff aid; it does not replace or modify the original 347-row response CSV or existing reviewer addenda.
