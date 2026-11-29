# BleGattTransport diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt`.
- Source SHA-256: `5bad4400d3951551a121bf4b2841711927909294fd87d1e9da028553ba787039`.
- Candidate comparison: source matches the frozen candidate path byte-for-byte. Inspected all 12 Kermit call sites and their dynamic inputs.
- Review type: implementer static source trace, not independent policy acceptance or runtime evidence.

## Source findings

Nine of the 12 messages are fixed transport labels for notification stall, malformed cancel, cancel receipt, busy rejection, cancellation, CTAP failure, stale notification callback, stale disconnect callback, and adapter-unavailable handling. Three diagnostic progress lines contain dynamic fields:

- Start: `operation` is mapped from only the first request byte to the closed set `MakeCredential`, `GetAssertion`, `GetInfo`, `ResetAuthenticator`, or `Other`.
- Completion: the same operation label, elapsed milliseconds computed with `System.nanoTime`, and a Boolean terminal-notification acknowledgement.
- Terminal response not queued: the same operation label, elapsed milliseconds, fixed `false`, and fixed reason `terminal_response_not_queued`.

No logger expression reads or serializes request/response bytes, credential/RP/user identity, GATT address, session generation, notification status code, exception class/message, or callback object. The GATT address is used for peer matching and connection state, but the corresponding stale-callback messages are fixed. CTAP handler exceptions are caught as `Exception` and replaced by a fixed status/log; cancellation is rethrown after a fixed cancellation label. The specific operation label can disclose which CTAP action occurred, and operation/timing events may correlate with timestamps; the reviewer should decide whether those values remain acceptable bounded private diagnostic metadata under project policy.

## Output evidence and limits

The source register's probes cover Bluetooth-unavailable handling, CTAP failure, malformed CMD_CANCEL, overlapping CMD_MSG, notification completion stall, and notification-initiation failure through configured writers on physical Mi A2/API 29 and API 35 AOSP emulator. The listed probes use fake GATT/session senders rather than a radio or peer and assert raw/hex synthetic payload markers absent. They do not prove production signing/mappings, real connection/session behavior, every callback race, or release current/rotated/fallback output.

This trace is implementer-side source analysis only. The reviewer should specifically assess whether CTAP operation/timing correlation is permitted and whether the synthetic sender evidence supports each disposition. Other stale-peer branches, physical BLE/OEM behavior, release routing/rotation/fallback and downstream/native retention remain UnVerified. T122 remains open.
