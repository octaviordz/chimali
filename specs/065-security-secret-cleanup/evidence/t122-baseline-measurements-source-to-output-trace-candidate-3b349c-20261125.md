# T122 BaselineMeasurements source-to-output trace — candidate 3b

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- `BaselineMeasurements.kt` SHA-256: `50F7AB766B915C76EBEA8C08CD56205FA76F37F2056CEF68BD6D13B1AF0F0119`.
- `LatencyProfiler.kt` (defines `LatencyOperation`) SHA-256: `733D43ED13ED89579E820E73DF23F5F95475660ED14568BF13F5E044C290BE83`.

## Direct Log.println sites and field provenance

The frozen candidate contains two `Log.println` call sites in `BaselineMeasurements.kt`, both at INFO priority under the fixed `ChimaliT003` tag.

| Direct output | Source of emitted values | Sensitivity assessment |
|---|---|---|
| `reportAccepted` summary | `operation.name` comes from the finite `LatencyOperation.logLabel` enum (`MakeCredential`, `GetAssertion`, `GetInfo`, `Other CTAP operation`); `operation_id` is a process-local incrementing integer; `total_ns`, `user_ns`, `processing_ns`, `internal_ns`, and `system_ns` are elapsed-time values; `internal_budget` is a fixed classification (`PASS`, `OVER_BUDGET`, `NOT_EVALUATED`); `reports_accepted` and `user_window_open` are booleans. | Reveals operation category and timing/status metadata. Source does not interpolate packet bytes, credential/RP identifiers, exception types/messages, or user-provided text into this log line. |
| `disconnect` incomplete record | Fixed literal `incomplete=true reason=disconnect`. | No payload, identifier, exception, or timing value. |

`trackResponse` indexes packets by byte-array identity to correlate the final send callback, but the logger uses only the associated `Operation` fields; it does not format the packet array. The process UUID used by `traceContext` is not interpolated into either `Log.println` message. These are source-level observations for this exact candidate, not claims about other emitters such as `AndroidLookupTraceEventSink`.

## Runtime evidence linked from matrix row 8

The retained direct-sink reports observe both output call sites on a physical Mi A2/API 29 and an AOSP API 35 emulator in non-debuggable, R8-minified/resource-shrunk diagnosticRelease:

- The accepted-response probe recorded `internal_budget=PASS` and the fixed disconnect record.
- The rejected-response/open-window probe recorded `reports_accepted=false`, `user_window_open=true`, `internal_ns=unavailable`, and `NOT_EVALUATED` cases.
- The timing-classification probe recorded `OVER_BUDGET` and the inconsistent-interval `unavailable` / `NOT_EVALUATED` case.
- Each probe asserted absence of raw, Base64, and hexadecimal forms of its synthetic packet marker from the matching process-Logcat segment.

These probes use development-signed diagnosticRelease APKs and the variant's diagnostic test keep rule. They do not establish production signing or the unmodified production R8 mapping. No real credential, wallet secret, or Bluetooth ceremony was used. Reviewers should assess the retained reports and excerpts directly; this implementation-authored trace does not make an independent disposition or close T122.
