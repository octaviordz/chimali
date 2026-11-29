# Ctap2ResponseBuilder diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResponseBuilder.kt`.
- Source SHA-256: `455b95ea1c4b3f705bfcd1942016e9323175491955ae13a9c8f6f673e870c917`.
- Candidate comparison: source matches the frozen candidate path byte-for-byte. This file has one Kermit logger expression, in `getInfoResponse`.
- Review type: implementer static source trace, not independent acceptance or runtime evidence.

## Source finding

The single `Logger.d` message emits fixed CTAP version and extension labels plus `info.aaguid.size`. It does not serialize the AAGUID bytes, serial number, firmware/version values, channel identifier, or response CBOR. `getInfoResponse` separately builds the CTAP response using the supplied authenticator information and encodes it; that protocol response is a peer-facing output, not this diagnostic sink. The logged AAGUID length is shape metadata and may identify a protocol structure size, but does not carry the AAGUID value.

## Output evidence and limits

- `evidence/t122-ctap2-response-builder-host-candidate-3b349c-20261123.md` reports a 1/1 host probe that captures the message and rejects synthetic AAGUID hex, serial and firmware markers in messages/throwables.
- `evidence/t122-ctap2-response-builder-physical-api29-api35-candidate-3b349c-20261123.md` reports 1/1 debug/test configured process-Logcat probes on physical Mi A2/API 29 and ASUS/API 35. The fixed version/extension text and `16bytes` AAGUID length appeared; synthetic AAGUID, serial, firmware and version markers were absent.

Evidence covers only this GetInfo diagnostic callsite and the named configured Logcat cohorts. Other response-builder methods, private-file/release routing, rotation/fallback, production signing/mappings, and provider/native or other OEM behavior remain unverified. No raw authenticator response or identifier appears in this logger expression; T122 remains open.
