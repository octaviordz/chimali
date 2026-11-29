# Android lookup trace sink source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate-equal sources reviewed: `AndroidLookupTraceEventSink.kt` SHA-256 `3c60b71de8a090fa92c2e2e79f583dbdc36400df126332fc95ec17a8c311c0b4`; `PerformanceTrace.kt` SHA-256 `8965d7d712ca1de17336ec1448939719c0a0627c91cf986e312de657afbd6e26`; `Fido2OperationTraceContext.kt` SHA-256 `01294f1d8091c59545bda6cae6efde5ae107f79ee455c62c81eae29197320227`; `BaselineMeasurements.kt` SHA-256 `50f7ab766b915c76ebea8c08cd56205fa76f37f2056cef68bd6d13b1af0f0119`; `RegisterCredentialUseCase.kt` SHA-256 `a431b4e4b522fdd71364658750f5800a32c22309308b539bd4c7d4d15d714228`.
- All five worktree sources match their frozen-candidate paths byte-for-byte.
- Review type: implementer static source trace, not independent policy acceptance or runtime evidence.

## Value and sink trace

`RegisterCredentialUseCase` calls the lookup section with the fixed name `Fido2.Registration.SettingsLookup`. `PerformanceTrace` obtains an operation context only for this exact section, Android API 29+, and enabled tracing; `BaselineMeasurements` supplies a UUID generated once per process and a monotonically incremented integer operation cookie for the active MakeCredential operation. Lookup and coroutine-segment cookies come from a process-local `AtomicInteger`. The trace context is not created for other operation types.

The sink's fixed Kermit tag is `ChimaliT062`. Its event names, trace segment name, and outcome/action values are closed constants/enums. The `mapping` record contains process UUID, operation cookie, lookup cookie and a Boolean. Resume/suspend records add segment cookie, thread ID and paired Boolean. Terminal records add a closed outcome and valid/complete Booleans. These values provide short-lived correlation among diagnostic events; the values can still reveal that a MakeCredential settings lookup occurred and can be associated by timestamps/process-local logs. No RP, account, user, credential, request, mnemonic, query, response, exception, or caller-supplied text is read by this sink. The dynamic message is assembled only from the bounded context fields above. Kermit writes at INFO through the configured writers; `runCatching` prevents writer exceptions from adding cause details. Android async trace markers use a fixed name and integer cookie, and the trace wrapper suppresses marker API failures without logging their exception.

This supports the existing CLS-FIDO-006 source classification of the values as bounded private diagnostic correlation metadata, not credential identity. The classification does not establish that timestamps/process correlation are acceptable under the project's privacy policy; independent review should confirm the boundary and retention expectations.

## Output evidence and limits

- `evidence/t122-android-lookup-trace-r8-mapped-release-api35-candidate-3b349c-20261123.md` reports a non-debuggable, R8-mapped `diagnosticRelease` API 35 run with tracing enabled. The configured private file contained mapping/resume/suspend/terminal records; the filtered system trace retained only fixed outer and coroutine S/F names. The target used development signing.
- `evidence/t122-android-lookup-trace-r8-api29-disabled-branch-candidate-3b349c-20261123.md` reports that the physical API 29 non-debuggable, non-profileable target had `Trace.isEnabled=false` and emitted no synthetic correlation session to the checked private file or process Logcat.
- `evidence/t122-android-lookup-trace-async-lifecycle-api29-api35-candidate-3b349c-20261123.md`, `evidence/t122-android-lookup-trace-deferred-terminal-api29-api35-candidate-3b349c-20261123.md`, and `evidence/t122-android-lookup-trace-outcomes-api29-api35-candidate-3b349c-20261123.md` cover their named debug/test callback, ordering and terminal branches.

These observations are branch/build/destination-specific. Production signing, all production reachability, private-file rotation/fallback for this sink, duplicate/rejected correlation and other race outcomes, full trace/log retention, non-AOSP OEM behavior, and iOS/native output remain unverified. The profileable API 29 overlay, where used, is a diagnostic-only variant and does not describe the frozen non-profileable manifest. This report makes no overall T122 pass claim.
