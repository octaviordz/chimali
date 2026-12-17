# T181 home request observer Compose follow-up

## Review request

This is a successor to `t181-home-request-observer-9905bc44-20261217`. It adds a real Compose/device-test source for T181 row `USAGE-U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER` at commit `2da866a8d65947f6431cc996828a408eca129718` / tree `2806dd6184c2769d788df527f4c4d64a43dd46c2`.

Please verify the package and candidate bindings, inspect whether the two Compose tests actually cover simultaneous registration/authentication, registration priority, stop/resume replay, completion, and replacement, and decide whether the evidence is sufficient. The instrumentation source compiled but was **not executed**. State whether a successful API 35 run is required before disposition. If required, keep the row unresolved until an authorized device/emulator run is available. Do not carry decisions to another candidate or transfer this T181 row into T188.

Reviewer eligibility: disclose prior participation and conflicts, and confirm non-authorship of implementation and tests. Prior participation alone is not disqualifying under the current owner rule.

## Candidate and scope

The implementation is the identity-based `PendingRequestNavigationTracker` introduced in candidate `9905bc44`; this successor adds `Fido2HomeEventObserverLifecycleTest`, which composes the actual observer under a controllable `LifecycleRegistry` and asserts callback counts through stop/resume and request replacement. The same source bindings for `Fido2HomeScreen`, `Fido2HomeViewModel`, and the tracker are included so the tests can be reviewed together.

## Validation and execution blocker

- `:feature:fido2:compileAndroidDeviceTest --offline --no-daemon --console=plain` completed successfully after the test source was finalized.
- Ktlint for `androidDeviceTest` and FIDO Detekt passed; commit-hook Local CI passed.
- The device test was not run. ADB could not start/connect on ports 5038 or 5037 (`could not read ok from ADB Server` / `cannot connect to daemon`). No emulator or physical-device result is claimed.
- The earlier four tracker host tests and the T249 packet remain preserved; they do not substitute for this unexecuted Compose test.

## Integrity

Run `python verify_packet.py --repository <checkout>` from the extracted packet. It checks the exact commit/tree and Git blobs for all four included source snapshots. Verify the packet manifest and ZIP sidecar/CRC before review.
