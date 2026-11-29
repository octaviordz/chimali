# Android lookup trace sink source-to-destination trace — candidate 3b

## Scope

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt`, SHA-256 `3c60b71de8a090fa92c2e2e79f583dbdc36400df126332fc95ec17a8c311c0b4`.
- Routing configuration sources in the same candidate: `ChimaliApplication.kt` `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5`; `Fido2Initializer.kt` `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db`; Android `BuildVariant.kt` `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371`; `PrivacyScrubbingLogWriter.kt` `a85df698762a984a2eaf5d76f25b4312dc7535b79c79e8f3c91d38e6839e8518`; `PrivacyLogScrubber.kt` `b5105885eca0fcde0109fe8cfdc44f118837a25a888ca2f6720a5ef6059f7e48`; `LocalCrashReportingLogWriter.kt` `ac8bb158f7ade974f93937006a50b839830be530e11a0ef8b547af3e43c32036`; `AndroidLogDirectoryProvider.kt` `5b1fd37ad9892f21f0e5fca5ce330f721fd14bc39ad99301a678da4db9400d1a`.
- Static map of the four INFO emission sites and the separate async platform trace route. This does not prove all output branches or destinations succeed.

## Destination map

`mapping`, `resumed`, `suspended`, and `terminal` format their fields and call the same private `emit` helper. `emit` invokes `logger.i` within `runCatching`, using the fixed Kermit tag `ChimaliT062`.

| Route | Gate and destination | Failure behavior |
|---|---|---|
| INFO diagnostic record | `Fido2Initializer` always configures `LocalCrashReportingLogWriter`; it accepts INFO and above and writes to the app-private log path. | The writer scrubs before storage. If file output fails, its fixed stderr fallback is attempted. The sink's outer `runCatching` suppresses exceptions escaping Kermit. |
| INFO Logcat record | Present only when `BuildVariant.isDebug` detects a debuggable application; the configured privacy-scrubbing writer sends the record to Logcat. | Scrubber/writer behavior is covered by shared configuration evidence; this source does not call Android Logcat directly. |
| Async system-trace marker | `resumed` calls `Trace.beginAsyncSection` and `suspended` calls `Trace.endAsyncSection` only when `paired`, API is at least 29, and `Trace.isEnabled()` is true. The section name is fixed; the integer cookie pairs the event. | The platform trace call is inside `runCatching`; an exception is swallowed. When a gate is false, no marker is emitted. This route is separate from Kermit and the private file. |

The four INFO messages contain fixed event names and bounded correlation/control metadata: process session, operation cookie, lookup cookie, segment cookie, thread ID, paired/accepted/valid/complete booleans, and a fixed terminal outcome enum. No credential, RP, account, host, payload, or exception content is interpolated. Correlation values can still reveal event relationships in diagnostic output and remain subject to the project's diagnostic-data policy.

## Runtime evidence and limits

Existing exact-candidate evidence covers configured debug output and paired markers on API 29/API 35, a mapped non-debuggable release-derived API 35 route with private-file output and markers, the API 29 non-profileable `Trace.isEnabled() == false` route with no correlation records, and a separate API 29 profileable overlay with ordinary R8 mappings and tracing enabled. It also covers selected returned/cancelled/failed outcomes and a deferred terminal ordering case.

These observations do not prove production signing, the frozen non-profileable API 29 product manifest's enabled-trace route, every duplicate/rejected correlation or race, writer rotation/fallback for this emitter, all upstream failures, OEM behavior, or iOS/native output. The trace is an implementer-side static map, not independent semantic review; T122 remains open.

Related evidence includes `t122-android-lookup-trace-sink-source-semantic-review-candidate-3b349c-20261124.md`, `t122-android-lookup-trace-r8-mapped-release-api35-candidate-3b349c-20261123.md`, `t122-android-lookup-trace-r8-api29-disabled-branch-candidate-3b349c-20261123.md`, and the API 29 profileable-overlay evidence under `candidate-3b-t122-lookup-trace-profileable-api29-20261124/`.
