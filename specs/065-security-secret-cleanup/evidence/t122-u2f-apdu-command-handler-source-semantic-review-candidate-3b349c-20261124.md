# U2F APDU command handler diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/U2fApduCommandHandler.kt`.
- Source SHA-256: `b1398deb49827e5a57f6cce1f66d77b7cd0d3a552ce8d41725a0e22f24f95df7`.
- Candidate comparison: source matches the frozen candidate path byte-for-byte. Inspected all seven Kermit call sites and the APDU payload fields read by each.
- Review type: implementer static source trace, not independent policy acceptance or runtime evidence.

## Source findings

The seven Kermit lines do not serialize the channel ID, APDU bytes, extracted CBOR data, credentials, RP/user identity, or exception details. Their fields are limited to:

- `payload.size` for the reassembled message length;
- a fixed empty-CTAP2-data label;
- the first extracted CBOR command byte, formatted as hexadecimal;
- fixed U2F register/authenticate labels;
- the unknown U2F instruction byte, formatted as hexadecimal;
- the declared extended-APDU length `lc` when extraction fails.

The byte and length fields are protocol shape metadata. The command/instruction byte can identify the operation type, and the lengths plus timestamps can correlate protocol activity. CLS-FIDO-005 permits bounded non-identifying command/length metadata while prohibiting the session channel identifier; the reviewer should confirm that the concrete command byte and correlation context stay inside that policy. The extracted CBOR body is handed to the operation launcher but the logger only reads its first byte. The extended APDU parser derives `lc` from two header bytes and logs it only for an insufficient-buffer branch.

## Output evidence and limits

- `evidence/t122-u2f-apdu-command-handler-configured-api29-20261123.md` and `evidence/t122-u2f-apdu-command-handler-configured-api35-20261123.md` cover the unknown-instruction branch through process Logcat on physical Mi A2/API 29 and API 35 AOSP emulator.
- `evidence/t122-u2f-additional-routes-configured-api29-candidate-3b349c-20261124.md` covers U2F_REGISTER, U2F_AUTHENTICATE, empty CTAP2-over-MSG, one-byte CTAP2 dispatch, and malformed extended APDU on physical API 29; it reports synthetic payload markers absent from filtered process Logcat.
- `evidence/t122-u2f-apdu-command-handler-host-candidate-3b349c-20261123.md` records host-side routing and logger coverage.

The device probes are diagnosticDebug/test-harness evidence; they do not establish release/R8 private-file behavior, real HID transport, current/rotated/fallback output, other OEMs, or every malformed APDU length. No raw command body or channel identifier was found in the logger expressions; T122 remains open.
