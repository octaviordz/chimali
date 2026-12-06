# T168 reviewer reassessment index — candidate 01b1d8a

## Bound review

- Candidate commit/tree: `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca` / `5e9342d1a4030efc643a985853cf1d85e5bce902`.
- Capture: `ed64c21a-7130-4c12-af91-1b949e1b8076`.
- Existing reviewer response: `t168-independent-review-response-01b1d8a-20261206/`.
- Existing disposition: **Pending — not approved for integration or release**; 348 rows, 84 Accepted with limitations and 264 Unresolved.

The packet, source inventory, response hashes, and each supplement verifier were independently checked. The original packet, blank template, and completed reviewer response remain unchanged.

## Reviewer reassessment materials

1. **Clipboard error report correction — `U-CLIP-ERROR-001`**: `t168-reviewer-correction-request-01b1d8a-20261206.md`. The response says the exact-candidate `ClipboardErrorTest.xml` report is absent, but it is present in the sealed capture and bound by the capture manifest. Reassess the row narrowly; that host test does not establish clipboard lifecycle, ownership, heap retention, or zeroization.
2. **Local Profile device tests — `t168-reviewer-followup-01b1d8a-20261206/`**: API 29 Mi A2 and API 35 AOSP ATD each report 7/7 `LocalProfileLifecycleTest` cases passed. Reassess `U-FIDO-LOCAL-PROFILE-DB-TEST-001`, and consider only narrow concrete-implementation evidence for `U-SEC-MASTER-SEED-PROVIDER-API-001`. The manifest and verifier bind both reports to candidate source hashes; these runs are supplemental, outside the original capture.
3. **Production app process restart — `t168-process-restart-followup-01b1d8a-20261206/`**: API 35 AOSP ATD two-phase run passed synthetic credential registration, force-stop, fresh-process recovery, and assertion signing. Reassess `U-APP-PROCESS-RESTART-TEST-001` narrowly. The target is debuggable `shrunkDebug`; R8 optimization/obfuscation and production signing are not proven.
4. **Wallet memory-trim callback — `t168-wallet-trim-followup-01b1d8a-20261206/`**: API 35 AOSP ATD `WalletSessionMemoryPressureCallbackTest` passed 1/1 and exercised three severe Android trim levels. Reassess `U-WALLET-TRIM-CALLBACK-TEST-001` narrowly. The cleanup record preserves that explicit uninstall calls returned `DELETE_FAILED_INTERNAL_ERROR`, followed by read-only queries confirming the isolated `.shrunk` target and test packages absent; the separate `com.chimali` app was not targeted.
5. **FIDO notification privacy — `t168-fido-notification-followup-01b1d8a-20261206/`**: API 35 AOSP ATD report passed both redacted-public-version and synthetic Android notification-removal cases. Reassess `U-FIDO-AUTH-NOTIFICATION-PRIVACY-DEVICE-TEST-001` narrowly; the report and post-run package check are candidate-bound and separately checksummed.
6. **Unmapped report attribution — `t168-reviewer-report-attribution-followup-01b1d8a-20261206/`**: Identifies ten unresolved rows whose inventory notes name passing tests and whose exact JUnit reports are in the sealed candidate capture, despite `matching_suite_count=0` and reviewer rationales saying there is no candidate-bound JUnit report. Six unique XML reports are bound with digests and test totals. Reassess the report-attribution statements; the crosswalk does not imply that these limited host tests justify accepting rows with unresolved runtime or heap requirements.
7. **Removed source rows — `t168-removed-source-reconciliation-01b1d8a-20261206/`**: Traces `U-FIDO-HMAC-PROCESSOR-OWNER-001` to its deletion and the candidate's separate local PRF deriver plus fail-closed CTAP extension behavior (three exact-candidate reports, 11/11 tests); traces `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` to its relocation into `:macrobenchmark`. The deleted-source verifier passes. The separate exact-candidate macrobenchmark supplement at `t168-macrobenchmark-01b1d8a-20261206/` records 1/1 test and five iterations on physical Mi A2/API 29 with five traces. Its API 35 ATD attempt failed in `FrameTimingMetric` (`Observed no expect/actual slices in trace`); no API 35 metrics or trace were retained. No performance threshold was defined. Reassess both rows while retaining API 35, renderer/heap, and OEM gaps as unresolved.

Each supplement contains its own source/evidence manifest, checksum index, and verifier. None updates the canonical coverage capture or the response CSV automatically.

## Required reviewer return

Please write a new reviewer-authored addendum or response folder. State the exact rows reassessed, revised five reviewer-owned fields for any changed row, updated row totals, overall disposition, rationale, and accepted limitations. Preserve all original artifacts. Keep unsupported production R8/signing, process-death clipboard clearing, native/provider/storage erasure, heap/physical-media erasure, live HID, and integration gates unresolved unless separate evidence supports them. Do not infer release readiness from these supplemental tests. T168 stays open unless all task and release gates are met.

The earlier reviewer response also has 106 Unresolved rows whose inventory status text mentions a test, a prior regression, or other pass evidence. Those descriptions are leads only: reassess them only where exact-candidate reports or supplemental artifacts substantiate the claim, and leave any unsupported portion unresolved with a specific rationale.
