# AndroidLookupTraceEventSink API 29 disabled-tracing branch — diagnosticRelease — 2026-11-23

## Candidate and build

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production sources: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/PerformanceTrace.kt` and `AndroidLookupTraceEventSink.kt`, unchanged from the frozen candidate.
- Built `:app:assembleDiagnosticRelease :app:packageDiagnosticReleaseAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticRelease --console=plain` with Gradle 9.6.0.
- Target APK SHA-256 `0f4c28d699f4904fee5ae584205cfdc83c18329d55be4e6a8f34061dbc4bd8dd`; instrumentation APK SHA-256 `8c582e9ee55bcbc965fe4e74d3e7c1667aeedec89b214c50f5eed62c846b8efb`; candidate R8 mapping SHA-256 `c0de6c2f56621a47868daa248592d056befc95af33e1f07551d306aae804f9fb`.
- The retained R8 excerpt from the API 35 release-derived run (SHA-256 `3c9f2d0c54520518dd3923f05cf5e7e0f930d643f93bd7c73979e44b0339758a`) confirms the ordinary mappings `PerformanceTrace -> ma2` and `Fido2OperationTraceContext -> a11`; the full mapping digest matches this build.
- The target manifest identifies `com.chimali.diagnosticrelease`; it has no `android:debuggable` or `profileable` element. The probe also asserted that the target was non-debuggable.
- Probe source SHA-256 `182b599ac59a87cd1d04ff665aa163d273fe4c63f3a7a67988c2f94802f8d643`; it calls the production suspend section by this candidate's ordinary R8 mappings, with no added keep rule or product source change.

## API 29 observation

On the physical Xiaomi Mi A2 / Android 10 / API 29, the instrumentation passed 1/1. `Trace.isEnabled()` was false before and after the mapped section. The section returned its synthetic result; the probe found zero correlation records for its synthetic session in the configured private file and none in process-filtered Logcat. This matches the production source gate: the operation context and correlation callbacks are enabled only when `Trace.isEnabled()` is true. Android's [Trace API](https://developer.android.com/reference/android/os/Trace) documents `isEnabled()` as the tracing-state check and notes that Trace methods internally check whether tracing is active.

The exact command, runner output, device/build facts and final probe source are retained in `candidate-3b-t122-lookup-trace-api29-nonprofileable-release-20261123/`. Both isolated app and instrumentation packages were uninstalled and verified absent; no log buffers were cleared.

## Limits

This verifies only the non-debuggable, non-profileable API 29 disabled-tracing path and the absence of this probe's correlation session from private-file and process Logcat outputs. It does not show trace markers from a trace-enabled API 29 app, collect a system trace, or establish production signing and mapping. The API 35 trace-enabled release-derived result remains documented separately in `t122-android-lookup-trace-r8-mapped-release-api35-candidate-3b349c-20261123.md`. T122 remains open.
