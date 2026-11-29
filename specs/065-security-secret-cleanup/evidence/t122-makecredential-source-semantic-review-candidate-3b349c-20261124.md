# MakeCredential diagnostic source semantic review — candidate 3b

## Scope and identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt`.
- Candidate source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- Source diff against frozen candidate: empty.
- Method: reviewed all 16 Logger calls and the values that feed their interpolations; compared with the per-emitter candidate-bound reports. Implementer source review only.

## Per-field result

- Fixed message/tag text: busy gate; generic FIDO2 and invalid-argument failures; request admission; registration dispatch/wait; generic registration failure; response encoding/length labels.
- Request-derived protocol metadata: `req.algorithms` is a list of checked `Int` COSE identifiers. It appears in unsupported-algorithm and successful-negotiation messages; the selected algorithm is also logged. The deprecated-algorithm warning logs the individual checked integer. No algorithm name is derived from caller text.
- Policy metadata: `credProtectPolicy` is validated through `CredentialProtectionPolicy.fromExtensions()` and is limited to the supported integers 1–3 before logging. It is an RP-selected registration policy, not a secret, but its association with a particular registration may be privacy-sensitive when correlated with surrounding records.
- Bounded status/size fields: `getSafeTimeout()` clamps the reported timeout to the configured minimum/maximum; registration success/failure booleans and response/authenticator-data lengths are emitted. No user/RP name or ID, user ID, credential ID, challenge hash, attestation format, response bytes, raw CBOR, provider value, exception class/message/cause, or stack is included in these calls.
- `MakeCredentialRequest.toString()` includes the algorithm list and policy, but the candidate handler has no Logger call passing that object or its `toString()` result. The reviewed direct log expressions do not serialize the request model.

## Evidence and reviewer judgment

Candidate-bound probes exercise invalid-CBOR, missing-user, missing-`pubKeyCredParams`, unsupported-algorithm, busy-gate, registration-failure, caller-cancellation, timeout, success and response-length branches on physical API 29; selected R8 diagnosticRelease runs also cover private-file output, and one release-derived probe covers current/rotated/fallback destinations. These are scoped branch observations, not full handler coverage or production signing/mapping evidence.

The written data-classification rule calls COSE algorithm identifiers public cryptographic metadata while warning that association with a named RP/account/user is privacy-sensitive. Based on source alone, the integer algorithm list, selected algorithm, validated policy (1–3), bounded timeout and lengths are non-secret protocol/outcome metadata; the handler does not log the RP/user/credential association itself. Whether timestamps, process logs or correlation with separately emitted operation records make these request-controlled values sensitive is a policy question for the independent reviewer. This is an inference, not an acceptance decision.

Remaining limits include the configurable minimum timeout branch; production mapping/signing and product APK reachability; other malformed-map orderings; untested handler branches/destinations; actual authenticator/BLE behavior; process death; additional device/OEM cohorts; direct/fallback behavior beyond retained probes; and iOS/native output. T122 remains open pending independent review and destination/source reconciliation.

## Cross references

- `evidence/t122-makecredential-unsupported-algorithm-configured-api29-candidate-3b349c-20261124.md`
- `evidence/t122-makecredential-registration-failure-configured-api29-candidate-3b349c-20261124.md`
- `evidence/t122-makecredential-rotation-fallback-r8-release-api29-candidate-3b349c-20261124.md`
- `docs/security/data-classification.md`
