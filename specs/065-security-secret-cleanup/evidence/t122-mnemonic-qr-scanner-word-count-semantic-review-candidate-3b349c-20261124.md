# T122 MnemonicQrScanner word-count diagnostic source review

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/MnemonicQrScanner.kt`.
- Candidate source SHA-256: `48dfd10d40cc0f23493e6229d3f3c5a0e3618d01060f29b8c02cd52067e07b3a`.
- Census: three active Logger calls at lines 42, 49 and 128; all three were checked in context.

## Diagnostic values

- Camera bind failure emits the fixed literal `Camera bind failed`; the exception parameter is unused and the callback receives the fixed `Camera error` string.
- Camera release failure emits the fixed literal `Failed to unbind camera on release`; exception details are not interpolated.
- The non-24-word QR warning emits only `tokenCount` and the constant `MNEMONIC_WORD_COUNT` (24). It does not interpolate `rawValue`, barcode content, words, identifiers or exception text. The raw value is passed to the count helper and is copied into a `CharArray` only on the accepted 24-word path; no Logger call receives that value.

## Evidence alignment and limits

`t122-mnemonic-qr-scanner-camera-failures-configured-api29-api35-candidate-3b349c-20261123.md` verifies the two fixed camera failure helpers with synthetic exceptions through configured debug/test writers on API 29 and API 35. A configured API 35 AOSP device probe now exercises the word-count warning through a CameraX image frame with a synthetic ML Kit result; the fixed count-only message reached private output/Logcat and the synthetic raw-value marker was absent. See `t122-mnemonic-qr-word-count-configured-api35-candidate-3b349c-20261124.md`. This does not establish real QR/ML Kit parsing, API 29/physical/OEM behavior, non-debuggable/release output, rotation/fallback, or all-device coverage. T122 remains open.
