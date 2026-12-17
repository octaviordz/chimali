# T181 home request observer reassessment

## Review request

Independently reassess T181 row `USAGE-U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER` against candidate commit `9905bc4449790f4e83ca3cebd25983f60e08e59d` (tree `1d6257c8eede2b91be9cf62f7087d7adbf24adc4`). The row was unresolved in the historical c90 review because it lacked direct evidence for simultaneous requests, lifecycle stop/resume, completion, and replacement.

Please review the source and evidence, then complete `reviewer-response.csv` and record a written rationale. State whether the change and evidence are sufficient for the bounded observer claim or whether an actual Compose lifecycle/device test is still required. Keep any remaining lifecycle, device, production, release, hosted integration, or broader T181 limitations explicit. Do not transfer the disposition to T188 or another candidate.

Reviewer eligibility: disclose prior participation and conflicts, and confirm that you did not author the implementation or its tests. Prior assessment participation by itself is not disqualifying under the project owner's current rule.

## Candidate changes

`Fido2EventObserver` now asks a `PendingRequestNavigationTracker` to claim the deferred request before navigating. The tracker is held by `Fido2HomeViewModel`, so the claim survives home-composable recreation while that ViewModel remains alive. It retains completion handles only, allows one active registration and authentication claim, gives a pending registration priority over authentication, releases a claim when its request completes, and does not let completion of a superseded request release its replacement.

## Candidate-bound validation

- Exact candidate and source blob bindings are checked by `verify_packet.py`.
- Focused post-commit command: `:feature:fido2:testAndroidHostTest --tests=com.chimali.fido2.presentation.navigation.PendingRequestNavigationTrackerTest --offline --no-daemon --console=plain`.
- Result: 4 tests, 0 failures, 0 errors, 0 skips; the retained JUnit XML is `PendingRequestNavigationTrackerTest.xml`.
- Focused Android main/host-test Ktlint and FIDO Detekt checks passed.
- The commit hook's local CI passed Ktlint, Detekt, release lint, merged-manifest policy checks, compile-all, unit tests, and KMP Android host tests. Hosted integration was not run.

## Scope limits

The tests exercise the tracker policy on the host JVM; they do not drive `Fido2EventObserver` through a real Compose lifecycle. No emulator or physical-device test was performed for this packet. The evidence does not establish process-death behavior, real CTAP-host behavior, physical BLE/HID behavior, production R8/signing, release readiness, hosted integration, or overall T181/T188 closure.

## Integrity

Run `python verify_packet.py --repository <checkout>` to check the exact commit/tree, all four Git source blobs, and the retained JUnit result. Then verify `SHA256SUMS.txt` and the transfer ZIP sidecar before review. The manifest excludes itself; the ZIP contains the manifest and all packet files.
