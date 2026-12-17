# T188 connected-host transport reassessment

## Review request

Independently reassess T188 row `USAGE-U-FIDO-CONNECTED-HOST-TRANSPORT-001` at candidate commit `b1cded2d8976bfdf0e3d50299f869352059122f6` (tree `1184fbb1a4a0899936b17f6b998759713de4803f`). The historical R5 decision was Unresolved because the transport-state model retained `BluetoothDevice`, exposed free-form error text, and lacked an exact host replacement/error/disconnect test.

Review whether the candidate changes and evidence support a bounded acceptance. Consider whether the existing state still intentionally exposes a device to in-process consumers, whether fixed state formatting sufficiently prevents accidental diagnostic leakage, and whether the host test proves former-device removal from the current state. Explicitly state whether evidence of real Bluetooth callbacks or runtime diagnostic sinks is required for the broader row. Return a disposition, rationale, limits and required follow-up. Do not alter historical f5/R5 decisions or transfer the decision to another candidate/register.

Reviewer eligibility: disclose prior participation and conflicts, and confirm non-authorship of these implementation and test changes. Prior assessment participation alone is not disqualifying under the owner's current rule.

## Change

`Fido2ConnectionState.Connecting`, `.Connected`, and `.Error` now override generated `toString()` with fixed labels (`Connecting`, `Connected`, `Error`). Their normal typed properties remain available to application code. `ProcessTransportSelectionTest` adds a synthetic host-state sequence for connect, host replacement, error, and disconnect; it asserts the current `StateFlow` references the replacement host, no longer holds the former host after replacement/error/disconnect, and formatted states do not include the supplied error marker.

## Candidate-bound checks

- `:feature:fido2:testAndroidHostTest --tests=com.chimali.fido2.data.transport.ProcessTransportSelectionTest --offline --no-daemon --console=plain` rerun after commit: 19 tests, 0 failures, 0 errors, 0 skips.
- Focused FIDO AndroidMain/AndroidHostTest Ktlint and Detekt checks passed.
- The commit-hook local CI passed; hosted integration was not run.
- `verify_packet.py` binds both source files and JUnit XML to the exact candidate.

## Limits

This is synthetic host/JVM evidence. It does not execute real Bluetooth callbacks, inspect OS or vendor logging sinks, establish heap erasure, or test physical devices, production R8/signing, release readiness, hosted integration, or broader T188 closure. The state still intentionally exposes its current `BluetoothDevice` and error message through typed properties while those states are active; the change redacts the string representation only.

## Integrity

Run `python verify_packet.py --repository <checkout>` from the extracted packet, then verify `SHA256SUMS.txt` and the archive sidecar. The packet manifest excludes itself; the ZIP includes the manifest and all packet files.
