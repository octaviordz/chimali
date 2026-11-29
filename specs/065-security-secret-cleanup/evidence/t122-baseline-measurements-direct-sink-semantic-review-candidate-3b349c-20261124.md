# BaselineMeasurements direct Logcat sink — source review, candidate 3b

## Scope and identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- `BaselineMeasurements.kt`: candidate inventory SHA-256 `50f7ab766b915c76ebea8c08cd56205fa76f37f2056cef68bd6d13b1af0f0119`.
- `LatencyProfiler.kt` (`LatencyOperation` closed enum): candidate inventory SHA-256 `733d43ed13ed89579e820e73df23f5f95475660ed14568bf13f5e044c290be83`.
- Both production sources are unchanged from candidate 3b.
- Method: trace the direct `Log.println` message construction and the direct-sink physical evidence. Implementer-side source inspection; not independent acceptance.

## Source result

`BaselineMeasurements.reportAccepted()` writes directly to `Log.println` under fixed tag `ChimaliT003`; it bypasses Kermit and the scrubber. The emitted fields are `operation`, process-local integer `operation_id`, elapsed/user/processing/internal/system nanosecond durations, fixed `internal_budget` enum text, accepted Boolean, and open-user-window Boolean. `operation` comes from the closed `LatencyOperation` enum (`MakeCredential`, `GetAssertion`, `GetInfo`, `Other CTAP operation`). `disconnect()` emits only `incomplete=true reason=disconnect`.

The method maps packet `ByteArray` objects by array identity only to count accepted reports; packet contents are not formatted or serialized. The operation state has no API for RP/user strings, credential identifiers, request bytes, host address/name, or exception input. The current call sites use fixed enum values. `processSession` UUID is not included in these direct `Log.println` lines; it is carried separately by `Fido2OperationTraceContext` to lookup tracing.

The data-classification register labels operation/trace correlation identifiers as `Private / Sensitive (Bounded diagnostic content)`, and says they must not be reused as user/session identity. The direct `operation_id` is an incrementing process-local integer, not a stable account or credential identifier. The API 29/API 35 release-derived probes show the fixed operation/timing and disconnect fields reach target-process Logcat while raw/Base64/hex packet markers remain absent. They do not test correlation with any separately logged identity or control OS/log-reader retention.

## Assessment and open limits

Source inspection plus the retained probe supports the narrow statement that this direct sink emits operational timing/correlation metadata and not synthetic packet contents or identity values. Under the written classification, the operation cookie and timing remain bounded private diagnostics; the explicit policy boundary is that they are not linked to user/RP/credential identity and are not reused as user/session identity. This is a source-based inference, not a policy acceptance.

The runtime evidence covers one successful response handoff and one incomplete-disconnect state on physical Mi A2/API 29 and API 35 AOSP emulator, in a development-signed minified diagnosticRelease target with a test-only keep rule. It does not prove production R8/signing, all operation states, all direct/configured sinks, Logcat retention/access, OEM differences, iOS/native behavior, or diagnostic correlation against other records. T122 remains open.

## Cross-reference

- `evidence/t122-baseline-measurements-direct-sink-diagnosticrelease-api29-api35-candidate-3b349c-20261123.md`
- `evidence/candidate-3b-t122-baseline-measurements-release-api29-api35-20261123/`
- `docs/security/data-classification.md` (CLS-FIDO-006)
